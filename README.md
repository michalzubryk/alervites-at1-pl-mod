# Alervites AT1 – polskie menu, mowa i nowe grafiki / Polish menu, speech and new graphics

> [!WARNING]
> **PL: Projekt wyłącznie w celach edukacyjnych. Modyfikacja może trwale uszkodzić radio i unieważnić gwarancję. Robisz to na własną odpowiedzialność.**
>
> **EN: For educational purposes only. Modifying the firmware may permanently damage the radio and void the warranty. You do this at your own risk.**

Nieoficjalny projekt, niezwiązany z producentem. / Unofficial project, not affiliated with the manufacturer.

| | Polski | English |
|---|---|---|
| Modyfikacja i wgrywanie / Modify and flash | [Instrukcja](docs/INSTRUKCJA.pl.md) | [Guide](docs/GUIDE.en.md) |
| Naprawa radia w pętli restartów / Fix a boot loop | [Naprawa](docs/NAPRAWA.pl.md) | [Recovery](docs/RECOVERY.en.md) |
| Teksty / Texts | [translations.csv](docs/translations.csv) | [translations.csv](docs/translations.csv) |
| Mowa / Speech | [voice.csv](docs/voice.csv) | [voice.csv](docs/voice.csv) |

## Szybki start / Quick start

Wymagane: Python 3 i **oryginalna** paczka `Alervites_PoC-AT1_Software_EU-EN-V26032.zip` od producenta.
Required: Python 3 and the **original** `Alervites_PoC-AT1_Software_EU-EN-V26032.zip` from the manufacturer.

```bash
python3 tools/at1_build.py Alervites_PoC-AT1_Software_EU-EN-V26032.zip hud
```

Style / styles: `hud`, `neon`, `flat`. Wynik wgrywa się programem producenta QMulti_DL. / Flash the result with the vendor's QMulti_DL tool.

| Styl / Style | Stan / Status |
|---|---|
| `hud` | sprawdzony na radiu / tested on a radio |
| polska mowa (nagrania) / Polish speech (recordings) | sprawdzona na radiu / tested on a radio |
| `neon`, `flat` | sprawdzone tylko pliki / files verified only, not tested on a radio |

![screens](previews/screens.png)
![icons](previews/icons.png)

## Dlaczego łatki, a nie gotowy ZIP? / Why patches instead of a full ZIP?

**PL:** Pełna paczka zawiera zamknięte oprogramowanie producenta (modem, bootloader, syntezator mowy). Repozytorium zawiera tylko zmienione fragmenty; z oryginału powstaje z nich gotowa paczka, a sumy SHA-256 pilnują zgodności.

**EN:** The full package contains the vendor's proprietary software (modem, bootloader, speech engine). This repository holds only the changed fragments; combined with the original they produce the complete package, verified with SHA-256.

## Licencja / License

Kod i własne grafiki: [MIT](LICENSE). Nazwa i logo Alervites należą do ich właściciela. / Code and own graphics: [MIT](LICENSE). The Alervites name and logo belong to their owner.
Nagrania w `voice/` / Recordings in `voice/`: wygenerowane / generated with [Piper](https://github.com/OHF-Voice/piper1-gpl), głos / voice `pl_PL-gosia-medium` (dane / dataset: CC0).

`welcome_debian_preview.jpg`: przerobione logo / modified Debian Open Use Logo, © 1999 Software in the Public Interest, Inc., LGPL-3.0+ / CC BY-SA 3.0.
