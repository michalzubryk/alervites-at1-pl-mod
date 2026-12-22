# Naprawa AT1 w pętli restartów

> **Tylko w celach edukacyjnych, na własną odpowiedzialność.** Metoda zadziałała na jednym radiu. Nie ma gwarancji, że zadziała na innym.

## Objawy

Po wgraniu złego firmware radio nie startuje, a komputer co kilka sekund widzi je na przemian jako:

| USB ID | Co to jest |
|---|---|
| `2c7c:6002` | modem Quectel, znika po ułamku sekundy |
| `2ecc:3004` | „Arom Usb Boot Port”, port rozruchowy |

Sprawdzenie w Linuksie: `journalctl -kf` albo `lsusb`. Jeśli port rozruchowy się pojawia, radio da się prawdopodobnie uratować.

## Dlaczego zwykłe wgrywanie nie działa

Port rozruchowy żyje tylko ok. **0,3 s**. W maszynie wirtualnej VirtualBox przejmuje go i resetuje, więc Windows nie zdąża odpowiedzieć.

## Rozwiązanie

Radio zostaje w trybie wgrywania, jeśli w tym czasie dostanie powitanie `UUUU` zakończone bajtem `0x7E`. Odpowiada wtedy `UABT` i „Downloading command detected”.

1. Naładuj baterię. Odłącz radio od stacji dokującej i huba, podłącz prosto do komputera z Linuksem.
2. Jeśli używasz VirtualBoxa, wyłącz filtr USB dla `2ecc`.
3. Uruchom program i podłącz radio:

   ```bash
   python3 tools/at1_catch.py
   ```

   Potrzebny jest dostęp do portu szeregowego (grupa `dialout`). Program niczego nie zapisuje w radiu.
4. Po komunikacie `CAUGHT` **nie odłączaj radia**.
5. W Windows uruchom QMulti_DL i wczytaj **oryginalną** paczkę EU-EN V26032.
6. Przekaż radio do maszyny wirtualnej: menu **Urządzenia → USB → Arom Usb Boot Port**.
7. Poczekaj na **UPGRADE SUCCESS** i włącz radio ręcznie.
8. Sprawdź sieć i IMEI.

## Czego nie robić

- Nie wgrywaj paczki z innego regionu.
- Nie odłączaj kabla w trakcie wgrywania.
- Nie pisz własnego programu zapisującego na zgadywanie: po powitaniu protokół używa ramek z bajtem `0x7E`, a błędny zapis może uszkodzić bootloader.
