#!/usr/bin/env python3
"""PL: Podmiana grafik w customer_usr.bin (LittleFS v1) bez zmiany struktury systemu plikow.
EN: Replace graphics inside customer_usr.bin (LittleFS v1) without touching the filesystem structure.

  at1_fs.py list    customer_usr.bin
  at1_fs.py extract customer_usr.bin OUT_DIR
  at1_fs.py replace customer_usr.bin GRAPHICS_DIR OUT.bin
"""
import os, struct, sys
B = 4096

def entries(d):
    out = {}; i = 2*B+16; end = 2*B+(struct.unpack_from('<I', d, 2*B+4)[0] & 0x7fffffff)-4
    while i < end:
        t, e, a, n = d[i:i+4]
        if t == 0x11: out[d[i+4+e+a:i+4+e+a+n].decode()] = struct.unpack_from('<II', d, i+4)
        i += 4+e+a+n
    return out

def spans(d, head, size):
    """CTZ skip-list -> [(offset, length)]; blocks > 0 start with 4-byte pointers that must be kept."""
    caps = []; idx = 0; rem = size
    while rem > 0:
        p = 0 if idx == 0 else 4*((idx & -idx).bit_length()); c = min(B-p, rem)
        caps.append((p, c)); rem -= c; idx += 1
    out = []; b = head
    for i in range(len(caps)-1, -1, -1):
        out.append((b*B+caps[i][0], caps[i][1]))
        if i: b = struct.unpack_from('<I', d, b*B)[0]
    return out[::-1]

def read(d, name): return b''.join(d[o:o+l] for o, l in spans(d, *entries(d)[name]))

def fit_jpeg(b, size):
    """Pad a JPEG with a COM segment to exactly `size` bytes."""
    p = size-len(b)
    if p < 0: raise SystemExit('JPEG too big: %d > %d bytes, lower the quality' % (len(b), size))
    if p == 0: return b
    if p < 4: return b[:-2]+b'\xff'*p+b[-2:]
    return b[:2]+b'\xff\xfe'+(p-2).to_bytes(2, 'big')+b'\0'*(p-4)+b[2:]

def replace(d, folder):
    out = bytearray(d); names = []
    for name, (h, s) in entries(d).items():
        p = os.path.join(folder, name)
        if name.lower()[-4:] not in ('.jpg', '.bmp') or not os.path.exists(p): continue
        new = open(p, 'rb').read()
        if name.lower().endswith('.jpg'): new = fit_jpeg(new, s)
        if len(new) != s: raise SystemExit('%s: size must be exactly %d bytes' % (name, s))
        k = 0
        for o, l in spans(d, h, s): out[o:o+l] = new[k:k+l]; k += l
        names.append(name)
    return bytes(out), names

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2: raise SystemExit(__doc__)
    d = open(a[1], 'rb').read()
    if a[0] == 'list':
        for n, (h, s) in entries(d).items(): print('%-20s %7d' % (n, s))
    elif a[0] == 'extract':
        os.makedirs(a[2], exist_ok=True)
        for n in entries(d): open(os.path.join(a[2], os.path.basename(n)), 'wb').write(read(d, n))
    elif a[0] == 'replace':
        r, n = replace(d, a[2]); open(a[3], 'wb').write(r); print(len(n), 'files replaced')
    else: raise SystemExit(__doc__)
