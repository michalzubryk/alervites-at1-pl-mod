# Recovering a boot-looping AT1

> **For educational purposes only, at your own risk.** This worked on one radio. There is no guarantee it will work on another.

## Symptoms

After flashing the wrong firmware the radio does not start, and every few seconds the computer sees it alternately as:

| USB ID | What it is |
|---|---|
| `2c7c:6002` | Quectel modem, gone after a fraction of a second |
| `2ecc:3004` | "Arom Usb Boot Port", the boot port |

To check on Linux: `journalctl -kf` or `lsusb`. If the boot port appears, the radio can probably be saved.

## Why normal flashing fails

The boot port lives for only about **0.3 s**. In a virtual machine, VirtualBox captures and resets it, so Windows never answers in time.

## Solution

The radio stays in download mode if it receives the greeting `UUUU` followed by byte `0x7E` within that window. It then answers `UABT` and "Downloading command detected".

1. Charge the battery. Connect the radio directly to a Linux computer, not through a dock or hub.
2. If you use VirtualBox, disable the USB filter for `2ecc`.
3. Run the program and connect the radio:

   ```bash
   python3 tools/at1_catch.py
   ```

   You need serial port access (the `dialout` group). The program writes nothing to the radio.
4. After `CAUGHT`, **do not unplug the radio**.
5. On Windows, start QMulti_DL and load the **original** EU-EN V26032 package.
6. Pass the radio to the virtual machine: **Devices → USB → Arom Usb Boot Port**.
7. Wait for **UPGRADE SUCCESS** and turn the radio on manually.
8. Check the network and the IMEI.

## What not to do

- Do not flash a package for another region.
- Do not unplug the cable while flashing.
- Do not write your own flasher by guesswork: after the greeting the protocol uses frames delimited by `0x7E`, and a bad write may damage the bootloader.
