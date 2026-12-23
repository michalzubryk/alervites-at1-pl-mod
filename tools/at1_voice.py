#!/usr/bin/env python3
"""Dopisuje polskie nagrania do spolszczonego customer_app.bin. Uzycie: at1_voice.py app.bin katalog_z_wav wynik.bin
Nagrania: WAV mono, 16 bitow, 8000 Hz. Potrzebny clang."""
import os,struct,subprocess,sys,tempfile,wave
BASE=0x8058e000;PART=0xc6000;HERE=os.path.dirname(os.path.abspath(__file__))
START_LIT=0x4278;MOWA_LIT=(0x3968,0x5a94,0xd4a4,0xf0cc,0x147fc,0x14a20,0x153b4,0x15494,0x156dc)
# plik, funkcja pobierajaca tekst, rodzaj (0 caly, 1 przedrostek + nazwa, 2 w srodku nazw, 3 powitanie), cisza na koncu [s]
WPISY=[('witaj',0x15d2c,3,0),('zalogowano',0x15d48,2,.3),('grupa_wybrana',0x15df0,0,.3),('grupa',0x15d64,1,.2),('naladuj',0x15d80,0,.3),
('polaczono',0x15d9c,0,.3),('rozmowa',0x15db8,1,.2),('brak_grup',0x15dd4,0,.3),('rozlaczono',0x15e0c,0,.3),('tryb_serwisowy',0x15e28,0,.3),('zeskanuj',0x163b4,0,.3)]
def ulaw(s):
    z=0x80 if s<0 else 0;s=min(abs(s),32635)+132;e=s.bit_length()-8
    return (~(z|e<<4|(s>>(e+3))&15))&255
def wczytaj(f,cisza):
    w=wave.open(f);assert (w.getnchannels(),w.getsampwidth(),w.getframerate())==(1,2,8000),f
    m=bytes(map(ulaw,struct.unpack('<%dh'%w.getnframes(),w.readframes(w.getnframes()))))+b'\xff'*int(8000*cisza)
    return m+b'\xff'*(-len(m)%160)
def kompiluj(**k):
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['clang','--target=thumbv7r-none-eabi','-mthumb','-mfloat-abi=soft','-mno-unaligned-access','-Os','-ffreestanding','-fno-builtin','-fno-unwind-tables','-fno-stack-protector','-fno-jump-tables','-Wall','-Wno-int-to-pointer-cast','-c',HERE+'/at1_voice.c','-o',t+'/a.o']+['-D%s=0x%xu'%i for i in k.items()],check=True)
        e=open(t+'/a.o','rb').read()
    sh,=struct.unpack_from('<I',e,32);n,x=struct.unpack_from('<HH',e,48);h=[struct.unpack_from('<10I',e,sh+40*i) for i in range(n)]
    d={e[h[x][4]+q[0]:e.index(b'\0',h[x][4]+q[0])].decode():e[q[4]:q[4]+q[5]] for q in h if q[1]!=8}
    zle=[a for a,v in d.items() if v and (a.startswith(('.rel.text','.data','.rodata','.bss')) or a=='.text')];assert not zle,zle
    return [d['.text.'+s] for s in('zadanie','powiedz','start')]
def dodaj(app,kat):
    b=bytearray(app+bytes(-len(app)%16));baza=BASE+len(b);sl=0x600   # stale miejsca: zadanie, powiedz, start, tablica
    adr=dict(zadanie=baza,powiedz=baza+sl,start=baza+2*sl,tablica=baza+3*sl);dz=adr['tablica']+16*(len(WPISY)+1)
    tab=b'';dane=b''
    for n,g,r,c in WPISY:
        m=wczytaj(os.path.join(kat,n+'.wav'),c);tab+=struct.pack('<4I',BASE+g+1,dz+len(dane),len(m),r);dane+=m
    kod=kompiluj(ZADANIE=adr['zadanie'],TABLICA=adr['tablica'])
    for k in kod: assert len(k)<=sl;b+=k.ljust(sl,b'\0')
    b+=tab+bytes(16)+dane;assert len(b)<=PART,'nagrania sa za dlugie'
    for l,stare,nowe in [(START_LIT,0x396c,adr['start'])]+[(l,0x38e8,adr['powiedz']) for l in MOWA_LIT]:
        assert struct.unpack_from('<I',b,l)[0]==BASE+stare+1;struct.pack_into('<I',b,l,nowe+1)
    return bytes(b),dict(adr,kod=sum(map(len,kod)),dzwiek=len(dane),sekund=len(dane)/8000,wolne=PART-len(b))
if __name__=='__main__':
    r,i=dodaj(open(sys.argv[1],'rb').read(),sys.argv[2]);open(sys.argv[3],'wb').write(r);print({k:hex(v) if v>BASE else v for k,v in i.items()},len(r))
