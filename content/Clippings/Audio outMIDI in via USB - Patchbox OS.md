---
title: "Audio out/MIDI in via USB - Patchbox OS"
source: "https://community.blokas.io/t/audio-out-midi-in-via-usb/5781/2"
author:
  - "[[jzellis]]"
published: 2025-04-01
created: 2026-04-12
description: "I’ve just bought a Pisound and got it all set up, and I’m wondering - is it possible to output audio over USB and/or MIDI in via USB from my MacBook? For example: if I connect my IPad Pro to my MacBook, it sees it as an…"
tags:
  - music-gear
  - "clippings"
---
[Giedrius](https://community.blokas.io/u/giedrius)

I haven’t attempted this, but it looks like Raspberry Pi 4 and 5 can run in USB OTG gadget mode.

In that case, you have to configure the USB functions implemented by Raspberry Pi using the configfs interface, in particular, the UAC (USB Audio Class) function.

See these links for documentation:

- [https://www.kernel.org/doc/html/v6.12/usb/index.html](https://www.kernel.org/doc/html/v6.12/usb/index.html)
- [https://www.kernel.org/doc/html/v6.12/usb/gadget\_configfs.html](https://www.kernel.org/doc/html/v6.12/usb/gadget_configfs.html)
- [https://www.kernel.org/doc/html/v6.12/usb/gadget-testing.html#uac2-function](https://www.kernel.org/doc/html/v6.12/usb/gadget-testing.html#uac2-function)

In addition to this, you should look for USB Gadget advice specific to Raspberry Pi’s, to see whether there’s any RPi specific config.txt changes necessary.

These docs should provide some ideas for keywords to search for on the Internet.

Keep in mind that this is generic to Linux and Raspberry Pi, so you don’t have to focus your search on Patchbox OS.

As a first step, getting Raspberry Pi get recognized by the host computer implementing any USB function like USB Serial, Network or any other kind of USB device would be a great starting point. That’d mean you have the USB functions working properly, the remaining part would be to configure the UAC function correctly, and it will likely would appear as a new ALSA audio device for you to use, which you could link with Pisound’s input and output.

---

As for Bluetooth MIDI - I think I saw something specific to it in experimental section of BlueZ (Linux Bluetooth stack), that had to be manually enabled. It might be necessary to have some daemon running too to make it work. I’ve briefly looked into this a few years ago, and determined some configuration had to be done and additional software had to be set up, hopefully these days it’s in better shape and more straightforward.

As a first step, it may have required making a custom build of BlueZ to enable MIDI support, some details here: [BlueZ with MIDI over BLE Support](https://tttapa.github.io/Pages/Ubuntu/Software-Installation/BlueZ.html)