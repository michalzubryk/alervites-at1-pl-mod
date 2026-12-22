#!/usr/bin/env python3
"""Polski zamiast chinskiego w aplikacji AT1 (V26032 EU). Angielski zostaje oryginalny.
Uzycie: spolszcz.py ORYGINALNY_customer_app.bin wynik.bin
Napisy w firmware maja wspolne koncowki, dlatego nie wolno ich nadpisywac w miejscu:
polskie teksty trafiaja w miejsce zwolnione po chinskich, a zmieniane sa tylko wskazniki jezyka chinskiego."""
import sys,struct,hashlib
MD5='c680fbb423adad10f184e6739ea0e9b8'
BASE=0x8058e000; TAB=(0x2c,0x7dc); TXT=(0x70ae8,0x71945); PUSTY=0x805fcd52
PL={
'欢迎使用公网对讲机':'Witaj w radiu PoC','已登录':'Zalogow.','进入':'Wejdz','请充电':'Naladuj radio','呼叫成功':'Polaczono','退出单呼':'Koniec rozm.','临时呼叫':'Rozmowa','没有群组':'Brak grup','未授权版本':'Blad','入组成功':'W grupie','已离线':'Offline','已进入工程模式':'Tryb serwisowy','工程测试':'Test fabr.','按键测试':'Test klaw','按住PTT说话':'Mow z PTT','按住耳机PTT说话':'Mow z PTT sluch.','PTT测试':'Test PTT','耳机PTT测试':'PTT sluch.','按下键下一项':'Nacisnij klawisz','正在录音':'Nagrywam','录音结束':'Nagrano','正在播放':'Odtwarz.','播放结束':'Koniec','解散':'Usun','退出':'Wyj.','菜单':'Menu','查询':'Szuk','快捷':'Skrot','请稍等...':'Czekaj...','操作失败!':'Nie udalo sie!','测试结束':'Koniec','群组已达上限!':'Limit grup!','没有创组权限!':'Brak prawa!','没有进组权限!':'Brak prawa!','没有删组权限!':'Brak prawa!','没有退组权限!':'Brak prawa!','超时!':'Za dlugo','提取分享码':'Kod grupy','群组ID:':'ID grupy:','分享码:':'Kod grupy:','组分享码':'Kod grupy','退出群组':'Opusc gr.','剩余有效时间:':'Waznosc:','中国移动':'China Mobile','中国电信':'China Telecom','中国联通':'China Unicom','公网对讲系统':'Siec komorkowa','讲话中':'Nadaje','临时':'Tym.','创建群组':'Nowa grupa','网络重置':'Reset sieci','群组名称:':'Grupa:','正在连接.':'Laczenie.','正在找网.':'Szukam sieci.','正在关机...':'Wylaczam...','低压关机':'Slaba bateria','请插卡!':'Wloz SIM!','没有网络':'Brak sieci!','登录失败':'Blad log.','请扫码绑定':'Skanuj kod','加组失败':'Nieudane','绑定码':'Kod pary','应用版本:':'Apl.:','插件版本:':'Wtyk.:','对讲版本:':'PoC:','模组:':'Modul:','模组版本:':'Wer. mod.:','扫码绑定':'Kod QR','确定':'OK','返回':'Wroc','单呼':'Wybor','未登录':'Wylogow.','主菜单':'Menu','解散群组':'Usun grupe','群组选项':'Ustawienia','关于':'Info','[上]加':'[^]+1','[下]移动':'[v]Dalej','确认还是取消?':'Na pewno?','加入群组':'Dolacz','输入分享码':'Wpisz kod','原始组':'Grupa glowna','保留':'Zost','替换':'Zamien','成功!':'Gotowe!','踢除成员':'Usun osobe','系统设置':'Ustawienia','背光设置':'Podswietlenie','功耗设置':'Zasilanie','语音选项':'Opcje glosu','按键提示音':'Klawisze','PTT提示音':'Ton PTT','SIM选项':'Karta SIM','开机提示音':'Glosn. startu','TTS音量':'Glos TTS','未检测到SIM':'Brak SIM','无数据':'Brak','时区设置':'Strefa','当前时区:':'Obecna:','选择时区:':'Wybor:','未激活':'Nieaktywne','已激活':'Aktyw.','已激活重启':'Aktyw.','呼入背光设置':'Podsw. odb.','耳机MIC增益设置':'Mikrofon sluch.','MIC增益设置':'Mikrofon','所有群组':'Grupy','成员列表':'Lista osob','呼叫无效':'Bledne pol.','临时对讲':'Rozmowa','详情':'Dane','选中':'Wybor','取消':'Nie','成员详情':'Dane osoby','本机':'To ja','群主':'Szef','下一位':'Nast.','上一位':'Pop.','键盘已上锁':'Blokada klaw.','繁忙...':'Zajety.','查询失败':'Blad','升级':'Aktual','版本更新':'Aktualizacja','当前版本':'Obecna','新版本':'Nowa','版本检测中':'Sprawdzam','版本可更新':'Jest nowa','当前最新版本':'Aktualna','电量不足\n请充电再试':'Slaba bateria\nNaladuj','升级会重启\n过程会黑屏\n用时约3分,勿断电\n确认升级吗':'Restart radia\nEkran zgasnie\nNie wylaczaj!\nPotrwa 3 min\nAktualizowac?','即将重启更新':'Restart...','临时成员':'Tymczas.','设备解绑':'Odlacz radio','未加入群组':'Brak grupy','语言设置':'Jezyk','我的位置':'Polozenie','最近提交时间':'Ost. wyslanie','经纬度坐标':'Wspolrz.','我的地址':'Adres','群组监听设置':'Nasluch','群组监听列表':'Nasluch grup','群组监听编辑':'Zmien nasluch','已监听':'Sluchane','重置并重启\n确认还是取消?':'Reset i restart\nNa pewno?','群组列表':'Lista grup',
' 语音选项':' Opcje glosu',' 背光设置':' Podswietlen.',' SIM选择':' Karta SIM',' 功耗模式设置':' Zasilanie',' 按键提示音':' Klawisze',' PTT提示音':' Ton PTT',' 时区设置':' Strefa',' 呼入背光设置':' Podsw. odb.',' 开机提示音':' Glosn. startu',' TTS音量':' Glos TTS',' 版本更新':' Aktualizacja',' 网络重置':' Reset sieci',' 语言设置':' Jezyk',' 设备解除绑定':' Odlacz radio',' MIC增益':' Mikr.',' 耳机MIC增益':' Mikr. sluch',
'常亮':'Zawsze','10 秒':'10 s','20 秒':'20 s','30 秒':'30 s','60 秒':'60 s','低功耗模式':'Oszczedny','高性能模式':'Wydajny','中文':'Polski','英语':'English','流畅模式':'Plynny','实时模式':'Na zywo','关闭':'Wyl.','打开':'Wl.','卡1':'SIM1','卡2':'SIM2','自动':'Auto',
'等级 1':'Poz. 1','等级 2':'Poz. 2','等级 3':'Poz. 3','等级 4':'Poz. 4','等级 5':'Poz. 5','等级1':'Poz.1','等级2':'Poz.2','等级3':'Poz.3','等级4':'Poz.4','等级5':'Poz.5','提示音1':'Ton 1','提示音2':'Ton 2','提示音3':'Ton 3','提示音4':'Ton 4',
'星期日':'Niedz.','星期一':'Pon.','星期二':'Wtorek','星期三':'Sroda','星期四':'Czwartek','星期五':'Piatek','星期六':'Sobota','邀请新成员':'Zapros','监听群组列表':'Nasluch grup',' 删除该成员':' Usun osobe',
}
# menu wiadomosci SMS: w oryginale tylko po chinsku, w obu jezykach
SMS={'消息删除':'Usun SMS','确定删除?':'Usunac?','消息格式化':'Kasuj SMS','确定删除所有？':'Usunac wsz.?','文本消息':'SMS','设备不支持':'Brak obsl.','返回':'Wroc','操作':'Opc.','文本选项':'Opcje','消息阅读':'Czytaj','>查阅':'>Czyt','>删除':'>Usun','>格式化':'>Czysc'}
# Teksty czytane przez syntezator (tylko angielska wymowa), zapisane fonetycznie. Nie pojawiaja sie na ekranie.
# Klucz: miejsce polskiego tekstu w tabeli. Spacje na koncu/poczatku oddzielaja nazwe uzytkownika lub grupy.
MOWA={
0x2c:'Vee tie. Rah dyo go toh veh',  # Witaj. Radio gotowe
0x34:' zah lo go vah no',            # <nazwa> zalogowano,<grupa>
0x3c:'Groopa ',                      # Grupa <nazwa>
0x44:'Nah wah dooy rah dyo',         # Naladuj radio
0x4c:'Po won cho no',                # Polaczono
0x5c:'Roz mova ',                    # Rozmowa <nazwa>
0x74:'Groopa vib rah nah',           # Grupa wybrana
0x7c:'Roz won cho no',               # Rozlaczono
0x84:'Trib servee sovy',             # Tryb serwisowy
0x54:'Zeh skah nooy cod',            # Zeskanuj kod (nieuzywany wpis 0x54 przejmuje mowe wpisu 0x20c)
}                                    # 0x64 'Brak grup' jest i czytane, i wyswietlane
JEZYK_MOWY=0x7e80   # funkcja zwracajaca zawsze 1 (angielski) -> skok do funkcji jezyka menu 0x7e74
SKAN_MOWA=0x163b4   # funkcja pobierajaca czytane 'Scan To Bind'
CHN={0x628:'Polski'}  # w menu angielskim pozycja "Chinese"
def u(b,k): return struct.unpack_from('<I',b,k)[0]
def st(b,p): x=p-BASE; return b[x:b.index(b'\0',x)]
def chinski(s): return any('\u4e00'<=c<='\u9fff' for c in s)
def spolszcz(o):
    assert hashlib.md5(o).hexdigest()==MD5,'to nie jest oryginalny customer_app.bin V26032 EU'
    b=bytearray(o);zm={};uz=set()
    for k in range(*TAB,4):
        p=u(o,k)
        if p==PUSTY: continue
        s=st(o,p).decode('cp936')
        if k in CHN: zm[k]=CHN[k]
        elif chinski(s): zm[k]=PL[s];uz.add(s)
    assert uz==set(PL),set(PL)-uz
    zm.update(MOWA)
    assert o[JEZYK_MOWY:JEZYK_MOWY+4]==bytes.fromhex('01207047'); struct.pack_into('<H',b,JEZYK_MOWY,0xe7f8)
    lit=SKAN_MOWA+0x1c; assert u(o,lit)==BASE+0x28; struct.pack_into('<I',b,lit,BASE+0x28-0x20c+0x54)
    struct.pack_into('<I',b,0x58,u(o,0x210))
    # napisy nadal uzywane przez cokolwiek poza zmienianymi wskaznikami
    zyje=bytearray(len(o))
    for k in range(0,len(o)-3,4):
        x=u(o,k)-BASE
        if k not in zm and TXT[0]<=x<TXT[1]:
            e=o.index(b'\0',x);zyje[x:e+1]=b'\1'*(e+1-x)
    wolne=[];i=TXT[0]
    while i<TXT[1]:
        e=o.index(b'\0',i)+1
        if not any(zyje[i:e]) and chinski(o[i:e-1].decode('cp936')):
            if wolne and wolne[-1][1]==i: wolne[-1][1]=e
            else: wolne.append([i,e])
        i=e
    razem=sum(e-a for a,e in wolne)
    for a,e in wolne: b[a:e]=b'\0'*(e-a)
    gdzie={}
    for t in sorted(set(zm.values()),key=lambda t:(-len(t),t)):
        q=t.encode('ascii')+b'\0';h=next((x+len(z)-len(t) for z,x in gdzie.items() if z.endswith(t)),None)
        if h is None: # taki sam napis (lub koncowka) juz istnieje w tekstach angielskich
            x=o.find(q,*TXT)
            while x>=0 and not all(zyje[x:x+len(q)]): x=o.find(q,x+1,TXT[1])
            if x>=0: h=x
        if h is None:
            r=min((r for r in wolne if r[1]-r[0]>=len(q)),key=lambda r:r[1]-r[0],default=None);assert r,('brak miejsca: '+t,sum(e-a for a,e in wolne),razem)
            h=r[0];b[h:h+len(q)]=q;r[0]+=len(q)
        gdzie[t]=h
    for k,t in zm.items(): struct.pack_into('<I',b,k,BASE+gdzie[t])
    i=0x6e2dc;n=0
    while i<0x6e39a:
        e=o.index(b'\0',i);s=o[i:e].decode('cp936')
        if s in SMS: q=SMS[s].encode();assert len(q)<=e-i;b[i:e]=q+b'\0'*(e-i-len(q));n+=1
        i=e+1
    assert n==len(SMS);print('wskaznikow',len(zm),'miejsca bylo',razem,'zostalo',sum(e-a for a,e in wolne))
    return bytes(b),zm
if __name__=='__main__':
    r,_=spolszcz(open(sys.argv[1],'rb').read());open(sys.argv[2],'wb').write(r)
