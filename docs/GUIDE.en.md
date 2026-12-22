# Modification and flashing guide

> **For educational purposes only. You may permanently damage the radio and lose the warranty.** You do everything at your own risk.

Applies only to **AT1, version EU-EN V26032**. Do not use it on the US/CA/MX version: its modem and memory layout differ.

## 1. Before you start

- Keep the original EU package. It is your way back.
- Write down your settings and the IMEI. Flashing also overwrites settings partitions.
- Charge the battery and read the [recovery guide](RECOVERY.en.md).

## 2. Build the package

```bash
python3 tools/at1_build.py Alervites_PoC-AT1_Software_EU-EN-V26032.zip hud
```

Use `neon` or `flat` instead of `hud` if you like. The tool stops if the original is not the supported one.

## 3. Flash

1. On Windows, install the Quectel driver and QMulti_DL from the vendor's package.
2. Copy the program and the ZIP to a folder without spaces, non-English characters or symbols, e.g. `C:\AT1\`.
3. Run QMulti_DL, click **Load FW Files** and choose the ZIP.
4. Turn the radio on and connect the cable. Do not unplug it until **UPGRADE SUCCESS**.
5. Turn the radio on manually. Language: **System Sets → Language Settings → Polski**.

## 4. Your own graphics

```bash
python3 tools/at1_fs.py list customer_usr.bin
python3 tools/at1_build.py ORIGINAL.zip custom my_folder OUT.zip
```

- Keep names, formats and dimensions (`customer_usr.bin` is inside the original ZIP).
- JPEG: baseline, not larger in bytes than the original. The tool pads it to the exact size.
- BMP: 24-bit, exactly the same file size.
- Icons ending in `1` sit on the highlighted row, so their background must stay blue (about `#0492FB`).
- `welcome.jpg` spans two blocks. The second starts with 4 filesystem bytes that must not be overwritten; `at1_fs.py` handles this.

## 5. Your own texts

Edit the `PL` dictionary in `tools/at1_translate.py`, then build in `custom` mode.

- Strings in the firmware **share their endings**: "Off" is the tail of "Low Power Off". Overwriting a string in place breaks others.
- An empty string ends an option list. That is why a bad translation gives **empty menus**.
- The tool avoids this: new texts go into the space freed by the Chinese ones, and only the Chinese language pointers change. English stays original.
- Use ASCII only, as the radio font has no Polish letters. Do not exceed the original length.

## 6. Polish speech

Voice prompts are read by an iFLYTEK speech synthesizer. No Polish voice was found in it, so the Polish prompts are spelled **phonetically** for the English voice, e.g. "Vee tie" for "Witaj".

- In the original, speech is fixed to English (the function at `0x7e80` always returns 1). The patch turns it into a jump to the menu language function: **Polski** speaks Polish, **English** speaks the original English.
- Spoken texts are separate from on-screen ones, so the screen keeps normal spelling. The exception is "Brak grup" (No Groups): the same text is spoken and displayed.
- Change the pronunciation in the `MOWA` dictionary in `tools/at1_translate.py`. List of prompts: [voice.csv](voice.csv).

## Limitations

- The voice has a foreign accent and reads group and user names in English.
- The synthesizer is part of the modem image, whose hash is stored in a certificate, so it is left alone.
