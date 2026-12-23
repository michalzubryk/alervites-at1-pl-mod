#!/usr/bin/env python3
"""PL: Buduje gotowa do wgrania paczke ZIP z ORYGINALNEJ paczki producenta i latek z tego repozytorium.
EN: Builds a ready-to-flash ZIP from the ORIGINAL vendor package and the patches in this repository.

  at1_build.py ORIGINAL.zip hud|neon|flat [OUT.zip]
  at1_build.py ORIGINAL.zip custom GRAPHICS_DIR OUT.zip      (own graphics, texts from at1_translate.py, recordings from voice/ - needs clang)
"""
import base64, copy, hashlib, json, os, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sha = lambda b: hashlib.sha256(b).hexdigest()

def apply(name, data):
    p = json.load(open(os.path.join(HERE, '..', 'patches', name)))
    if sha(data) != p['source_sha256']: raise SystemExit('Wrong original %s - only AT1 EU-EN V26032 is supported. Nothing was written.' % p['file'])
    b = bytearray(data)
    for o, s in p['segments']: s = base64.b64decode(s); b[o:o+len(s)] = s
    if sha(b) != p['result_sha256']: raise SystemExit('Patch verification failed: '+name)
    return bytes(b)

def main(a):
    if len(a) < 2 or a[1] not in ('hud', 'neon', 'flat', 'custom') or (a[1] == 'custom' and len(a) != 4): raise SystemExit(__doc__)
    z = zipfile.ZipFile(a[0]); app, usr = z.read('customer_app.bin'), z.read('customer_usr.bin')
    if a[1] == 'custom':
        from at1_translate import spolszcz
        from at1_fs import replace
        from at1_voice import dodaj
        new = {'customer_app.bin': dodaj(spolszcz(app)[0], os.path.join(HERE, '..', 'voice'))[0], 'customer_usr.bin': replace(usr, a[2])[0]}; out = a[3]
    else:
        new = {'customer_app.bin': apply('customer_app-pl.json', app), 'customer_usr.bin': apply('customer_usr-%s.json' % a[1], usr)}
        out = a[2] if len(a) > 2 else 'AT1_EU-EN-V26032-PL-%s.zip' % a[1].upper()
    if os.path.exists(out): raise SystemExit(out+' already exists')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as w:
        for i in z.infolist():
            d = new.get(i.filename); w.writestr(copy.copy(i), z.read(i.filename) if d is None else d, compress_type=i.compress_type)
    if zipfile.ZipFile(out).testzip(): raise SystemExit('ZIP verification failed')
    print('OK:', out)
if __name__ == '__main__': main(sys.argv[1:])
