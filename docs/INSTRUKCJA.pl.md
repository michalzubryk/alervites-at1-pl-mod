# Instrukcja modyfikacji i wgrywania

> **Tylko w celach edukacyjnych. Możesz trwale uszkodzić radio i stracić gwarancję.** Wszystko robisz na własną odpowiedzialność.

Dotyczy wyłącznie **AT1, wersja EU-EN V26032**. Nie używaj na wersji US/CA/MX: ma inny modem i podział pamięci.

## 1. Zanim zaczniesz

- Zachowaj oryginalną paczkę EU. To Twój ratunek.
- Zapisz ustawienia i numer IMEI. Wgrywanie nadpisuje też partycje z ustawieniami.
- Naładuj baterię i przeczytaj [opis naprawy](NAPRAWA.pl.md).

## 2. Zbuduj paczkę

```bash
python3 tools/at1_build.py Alervites_PoC-AT1_Software_EU-EN-V26032.zip hud
```

Zamiast `hud` możesz wpisać `neon` lub `flat`. Narzędzie przerwie pracę, jeśli oryginał jest inny niż obsługiwany.

## 3. Wgraj

1. Zainstaluj w Windows sterownik Quectel i program QMulti_DL z paczki producenta.
2. Skopiuj program i ZIP do folderu bez spacji, polskich znaków i symboli, np. `C:\AT1\`.
3. Uruchom QMulti_DL, kliknij **Load FW Files** i wybierz ZIP.
4. Włącz radio i podłącz kabel. Nie odłączaj go aż do **UPGRADE SUCCESS**.
5. Włącz radio ręcznie. Język: **System Sets → Language Settings → Polski**.

## 4. Własne grafiki

```bash
python3 tools/at1_fs.py list customer_usr.bin
python3 tools/at1_build.py ORYGINAL.zip custom moj_folder WYNIK.zip
```

- Zachowaj nazwy, formaty i wymiary (`customer_usr.bin` jest w oryginalnym ZIP-ie).
- JPEG: zwykły (baseline), nie większy w bajtach niż oryginał. Narzędzie dopełni go do dokładnego rozmiaru.
- BMP: 24 bity, dokładnie ten sam rozmiar pliku.
- Ikony z końcówką `1` leżą na podświetlonym wierszu, więc ich tło musi zostać niebieskie (ok. `#0492FB`).
- `welcome.jpg` zajmuje dwa bloki. Na początku drugiego są 4 bajty systemu plików, których nie wolno nadpisać; `at1_fs.py` o to dba.

## 5. Własne teksty

Edytuj słownik `PL` w `tools/at1_translate.py`, a potem zbuduj paczkę w trybie `custom`.

- Napisy w firmware **współdzielą końcówki**: „Off” to koniec „Low Power Off”. Nadpisanie tekstu w miejscu psuje inne napisy.
- Pusty napis kończy listę opcji. Dlatego błędne tłumaczenie daje **puste menu**.
- Narzędzie omija problem: polskie teksty trafiają w miejsce po chińskich, a zmieniane są tylko wskaźniki języka chińskiego. Angielski zostaje oryginalny.
- Używaj tylko liter ASCII, bo czcionka radia nie ma polskich znaków. Nie przekraczaj długości oryginału.

## 6. Polska mowa

Wbudowany syntezator iFLYTEK nie ma polskiego głosu, dlatego 11 komunikatów to **polskie nagrania** odtwarzane zamiast niego. Lista: [voice.csv](voice.csv).

- Przy języku **Polski** radio odtwarza nagranie, a nazwę osoby lub grupy doczytuje syntezator. Przy **English** mowa zostaje oryginalna.
- Nagranie przerywa się, gdy zacznie się rozmowa. Jeśli się nie uruchomi, radio czyta zapis fonetyczny (np. „Vee tie” zamiast „Witaj”).
- Głośność: „Glos TTS”, a dla powitania „Glosn. startu”.

**Własne nagrania:** podmień pliki w folderze `voice/` (WAV, mono, 16 bitów, 8000 Hz, te same nazwy) i zbuduj paczkę w trybie `custom`. Potrzebny jest `clang`. Razem mieści się ok. 20 sekund.

**Jak to działa**
- Partycja aplikacji ma 811008 bajtów, a oryginalna aplikacja 645588. Kod i nagrania (8 bitów, µ-law) są dopisane za jej końcem.
- W starej części zmienia się tylko 10 wskaźników do funkcji mówiących. Kod jest w `tools/at1_voice.c` i używa wyłącznie funkcji, które aplikacja sama wywołuje.
- W oryginale mowa jest na stałe angielska (funkcja `0x7e80`). Łatka zamienia ją na skok do funkcji języka menu.

## Ograniczenia

- Nazwy osób i grup czyta angielski syntezator, więc mają obcy akcent.
- Syntezator jest częścią obrazu modemu, którego suma jest w certyfikacie, więc go nie ruszamy.
