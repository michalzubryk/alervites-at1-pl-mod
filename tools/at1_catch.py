#!/usr/bin/env python3
"""PL: Lapie AT1 w petli restartow i zatrzymuje go w trybie wgrywania (Linux). Nic nie zapisuje w radiu.
EN: Catches a boot-looping AT1 and holds it in download mode (Linux). Writes nothing to the radio.

  at1_catch.py [SECONDS]      default 60
"""
import fcntl, glob, os, select, sys, termios, time, tty

def find():
    if os.environ.get('AT1_PORT'): return os.environ['AT1_PORT']
    for t in glob.glob('/sys/class/tty/ttyACM*'):
        d = os.path.realpath(t+'/device/..')
        try:
            if open(d+'/idVendor').read().strip() == '2ecc' and open(d+'/idProduct').read().strip() == '3004': return '/dev/'+os.path.basename(t)
        except OSError: pass

def attempt(path, hold=4):
    fd = os.open(path, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
    try:
        fcntl.ioctl(fd, termios.TIOCEXCL); tty.setraw(fd); t = time.time(); got = b''
        while time.time()-t < hold:
            if b'UABT' not in got: os.write(fd, b'UUUU\x7e')
            if select.select([fd], [], [], .01)[0]:
                r = os.read(fd, 4096)
                if not r: raise OSError('port disappeared')
                got += r
        return got
    finally: os.close(fd)

def main():
    end = time.time()+(float(sys.argv[1]) if len(sys.argv) > 1 else 60); print('Waiting for USB 2ecc:3004 ...', flush=True)
    while time.time() < end:
        p = find()
        if not p: time.sleep(.002); continue
        try: got = attempt(p)
        except OSError as e: print('lost, retrying:', e, flush=True); time.sleep(.005); continue
        if b'UABT' in got: print('CAUGHT:', got[:70], '\nThe radio now waits in download mode. Do not unplug it.'); return 0
    print('Not caught.'); return 1
if __name__ == '__main__': sys.exit(main())
