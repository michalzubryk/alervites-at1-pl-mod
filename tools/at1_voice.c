/* Polskie nagrania zamiast syntezatora. Kod dopisany za koncem customer_app.bin (AT1 V26032 EU).
   Uzywa tylko funkcji, ktore aplikacja sama juz wywoluje; adresy z analizy skat_record_play i obslugi +POC:TTS.
   Po polsku: nagranie, a potem ewentualna nazwa z syntezatora. Po angielsku: oryginalna mowa bez zmian. */
typedef unsigned char u8; typedef short s16; typedef unsigned u32;
#define F(ret,adr,...) ((ret(*)(__VA_ARGS__))(0x8058e000u+(adr)+1))
#define jezyk_menu   F(int,0x7e74,void)                 /* 0 polski, 1 angielski */
#define mowa_startu  F(void,0x396c,const char*)         /* powitanie z syntezatora z glosnoscia startu */
#define mowa         F(void,0x38e8,const char*)         /* pozostale komunikaty z syntezatora */
#define zdarzenie    F(void,0x56db8,int)                /* 0: +POC:TTS,1 (wzmacniacz wl.), 1: +POC:TTS,0 */
#define pcm_open     F(void*,0x5b984,const void*,int)
#define pcm_write    F(int,0x5b9f8,void*,const void*,int)
#define pcm_close    F(int,0x5ba38,void*)
#define spij         F(int,0x5c8b0,u32)
#define zadanie_nowe F(int,0x5c7bc,void*,u32,u32,const char*,void*,void*,void*)
#define zadanie_kasuj F(int,0x5c810,void*)
#define przydziel    F(void*,0x5cc68,u32)
#define zwolnij      F(void,0x5cc98,void*)
#define ZAJETE   (*(volatile u32*)0x7e4259c8u)          /* uchwyt skat_record_play, tu: trwa nagranie */
#define PCM_8K   ((const void*)0x7e420ab0u)             /* {1 kanal, 8000 Hz} */
#define UST      ((volatile u8*)0x7e4275a7u)            /* [0x11] glosnosc startu, [0x12] glosnosc TTS, 0 = wyl., 1-5 */
#define ROZMOWA  (*(volatile u8*)0x7e426e3du || *(volatile u8*)0x7e426e3eu)  /* ktos mowi / ja nadaje */
#define TTS_TRWA (*(volatile u8*)0x7e426e3fu)
#define NAZWA    ((const char*)0x80620ff5u)
#define W static inline __attribute__((always_inline))
enum { CALY=0, PRZEDROSTEK=1, SRODEK=2, START=3 };
typedef struct { const char *(*tekst)(void); const u8 *dane; u32 dl, rodzaj; } Wpis;
typedef struct { void *uchwyt; const Wpis *w; u32 poziom; char pelny[132], reszta[132]; } Zlec;

__attribute__((section(".text.zadanie"))) void zadanie(Zlec *z)
{
    s16 buf[160]; const u8 *p=z->w->dane; u32 zostalo=z->w->dl; int bledy=0, grano=0; void *h;
    u32 poziom=z->poziom, wzm = poziom>=5?256:poziom==4?176:poziom==3?112:poziom==2?64:32;
    int start = z->w->rodzaj==START;
    spij(start?500:20);
    for(int i=0;ZAJETE;i++){ if(i>200) goto koniec; spij(50); }
    ZAJETE=1;
    if(!ROZMOWA && (h=pcm_open(PCM_8K,9))!=0){
        zdarzenie(0); spij(100);
        while(zostalo>=160 && bledy<100 && !ROZMOWA){
            for(int i=0;i<160;i++){ u32 v=(u8)~p[i]; int t=(int)((((v&15)<<3)+132)<<((v>>4)&7))-132; if(v&128)t=-t; buf[i]=(s16)((t*(int)wzm)>>8); }
            const u8 *b=(const u8*)buf; int n=320;
            while(n>0 && bledy<100){ int r=pcm_write(h,b,n); if(r>0){ if(r>n)r=n; grano=1; b+=r; n-=r; } else bledy++; spij(15); }
            p+=160; zostalo-=160;
        }
        pcm_close(h); zdarzenie(1); spij(50);
    }
    const char *t = grano ? z->reszta : z->pelny;       /* bez nagrania: caly komunikat fonetycznie */
    if(*t){
        for(int i=0;i<20 && TTS_TRWA;i++) spij(50);
        if(start) mowa_startu(t); else mowa(t);
        for(int i=0;i<30 && !TTS_TRWA;i++) spij(50);
        for(int i=0;i<100 && TTS_TRWA;i++) spij(100);
    }
    ZAJETE=0;
koniec:
    zwolnij(z); zadanie_kasuj(0);
}
W int zlec(const Wpis *w,u32 poziom,const char *t,int a,int b)  /* reszta = t bez znakow a..b-1 */
{
    Zlec *z=przydziel(sizeof(Zlec)); if(!z) return 0;
    int i,j=0; z->uchwyt=0; z->w=w; z->poziom=poziom;
    for(i=0;t[i] && i<131;i++){ z->pelny[i]=t[i]; if(i<a||i>=b) z->reszta[j++]=t[i]; }
    z->pelny[i]=0; z->reszta[j]=0;
    if(zadanie_nowe(&z->uchwyt,0x4000,0x67,NAZWA,(void*)(ZADANIE+1),z,0)==0) return 1;
    zwolnij(z); return 0;
}
W int zgodne(const char *t,const char *k){ int n=0; while(k[n]){ if(t[n]!=k[n]) return 0; n++; } return n; }

__attribute__((section(".text.powiedz"))) void powiedz(const char *t)
{
    u32 poziom=UST[0x12]; const Wpis *w=(const Wpis*)TABLICA;
    if(t && poziom && jezyk_menu()==0){
        for(;w->tekst;w++){
            if(w->rodzaj==START) continue;
            const char *k=w->tekst(); int n;
            if(w->rodzaj==SRODEK){
                for(int i=0;t[i] && i<128;i++) if((n=zgodne(t+i,k))){ if(zlec(w,poziom,t,i,i+n)) return; goto stara; }
            } else if((n=zgodne(t,k)) && (w->rodzaj==PRZEDROSTEK || !t[n])){ if(zlec(w,poziom,t,0,n)) return; goto stara; }
        }
    }
stara:
    mowa(t);
}
__attribute__((section(".text.start"))) void start(const char *t)
{
    u32 poziom=UST[0x11]; const Wpis *w=(const Wpis*)TABLICA;   /* wpis 0 = powitanie */
    if(poziom && poziom<=5 && jezyk_menu()==0 && zlec(w,poziom,t,0,1000)) return;
    mowa_startu(t);
}
