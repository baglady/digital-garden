---
type: note
tags:
  - music-gear
  - note
  - research
  - writing-brand
created: 2026-04-12
---

```markdown
# The Ultimate Patchbox / Norns / Organelle / ESP32 Networking Matrix
## A Guide to Audio, OSC, MIDI, CV, and Sound Art Integration

This document outlines practical, implementable combinations for a rig consisting of a Raspberry Pi 3B (Patchbox OS), Monome Norns, Critter & Guitari Organelle, ESP32 microcontrollers, and various MIDI/CV/Audio peripherals. 

---

## Table of Contents
1. [OS Comparison: Patchbox OS vs. Vanilla Debian + Pure Data](#1-os-comparison-patchbox-os-vs-vanilla-debian--pure-data)
2. [Networking & Routing (OSC/MIDI)](#2-networking--routing-oscmidi)
3. [Multichannel Audio & Spatial Sound](#3-multichannel-audio--spatial-sound)
4. [ESP32 & Physical Computing / IoT Sound Art](#4-esp32--physical-computing--iot-sound-art)
5. [Recording, Field Work & Microphones](#5-recording-field-work--microphones)
6. [Norns + Organelle Specific Synergies](#6-norns--organelle-specific-synergies)
7. [Generative & Installation Art](#7-generative--installation-art)

---

## 1. OS Comparison: Patchbox OS vs. Vanilla Debian + Pure Data

Before building, understand the foundation. Patchbox OS is essentially Debian, but heavily modified for real-time audio.

| Feature | Patchbox OS | Vanilla Debian + Pure Data |
| :--- | :--- | :--- |
| **Real-Time Kernel** | Pre-installed (`PREEMPT_RT`). Plug-and-play low latency. | You must compile and install the RT kernel manually. |
| **Audio Permissions** | Pre-configured `audio` group rights, `limits.conf` optimized for `jackd`. | Requires manual sysadmin tweaking to prevent audio dropouts/xruns. |
| **JACK/Patchbay** | Pre-configured with `jackd` and a web-based Patchbay GUI to route audio visually. | Requires installing QjackCtl, patching manually via CLI or GUI. |
| **Boot Time & Headless** | Highly optimized for headless boot directly into a specific audio daemon (e.g., Pure Data,录音). | Standard systemd boot; takes longer to reach a ready audio state. |
| **Ecosystem** | Native support for Blokas hardware (soundcards), easy 1-click installers for Pure Data, Reaper, etc. | Standard `apt-get`. You build the ecosystem yourself. |
| **Verdict** | **Use Patchbox.** It saves 10+ hours of Linux sysadmin work and guarantees your Pi 3B won't choke on audio latency. | Only use if you need a very specific, modern Debian library not supported in Patchbox's slightly older base. |

---

## 2. Networking & Routing (OSC/MIDI)

### A. OSC-to-MIDI Bridge (Norns -> Pi -> Organelle)
*The Organelle has no WiFi. Use the Pi as a wireless translator.*
* **Simplest Implementation:** Use **[mrpeach/osc]** library in Pure Data on the Pi. 
* **How:** Load `[unpackOSC]` in Pd -> route to `[ctlout]` or `[noteout]`. Pd is launched headless at boot via Patchbox.
* **Links:** 
  * [mrpeach Pd libraries (SourceForge)](https://sourceforge.net/projects/pure-data/files/libraries/mrpeach/)
  * [Alternative Python script: `python-osc` + `mido`](https://github.com/attwad/python-osc) (easier for non-Pd users to write custom routers).

### B. Wireless Network MIDI (RTPMIDI)
*Send MIDI from an iPad/Laptop over WiFi to the Pi, which forwards it to Norns/Organelle via USB.*
* **Simplest Implementation:** Install `rtpmidi` on Patchbox.
* **Links:** 
  * [Tobias Erichsen's RTPMIDI](https://www.tobias-erichsen.de/software/rtpmidi.html) (The standard for this).
  * [Tutorial: Headless RTPMIDI on Raspberry Pi](https://gist.github.com/geekman/7d29d32a6a3a78e81f64b91150f21857)

### C. Pi as an Audio-to-CV Converter
*Take audio from Norns, extract pitch/envelope, output CV to modular.*
* **Simplest Implementation:** A Pure Data patch using `[sigmund~]` for pitch tracking and `[env~]` for amplitude.
* **How:** Output Pd audio to a **DC-coupled** USB audio interface (e.g., MOTU, Audiofuse). The DC offset from Pd acts as CV.
* **Links:**
  * [Pure Data FLOSS Manual: Envelopes and Pitch Tracking](https://write.flossmanuals.net/pure-data/envelopes-and-asr/)

---

## 3. Multichannel Audio & Spatial Sound

### A. 8-Channel Ambisonics/Spatializer
*Distribute Norns stereo audio across an 8-channel gallery installation.*
* **Simplest Implementation:** Pure Data with the **IEM Ambisonics Library (`iemlib`)**.
* **How:** Plug an 8-channel USB interface into the Pi. Run a Pd patch that takes Norns stereo input, pans it in a 3D space using `[iemmatrix]`, and outputs to 8 channels.
* **Links:**
  * [IEM Pd Libraries (GitLab)](https://git.iem.at/pd/iemlib)
  * [Spatial Audio coding in Pd (Research Paper/Examples)](https://iem.at/research/spatial-audio/)

### B. Headless Multitrack Mixing & Recording
*Record Norns and Organelle on separate tracks automatically.*
* **Simplest Implementation:** **Non-Mixer** and **Non-Timeline** (or **Ardour** headless) on Patchbox.
* **How:** Patchbox has a 1-click installer for Non-Daw. Route Norns (USB Audio 1) and Organelle (USB Audio 2) into separate Non-Mixer channels. Record via OSC commands from Norns.
* **Links:**
  * [Non-DAW / Non-Mixer (GitHub)](https://github.com/non-non/non)
  * [Ardour Headless Operation Guide](https://manual.ardour.org/running-ardour/using-ardour-without-a-gui/)

---

## 4. ESP32 & Physical Computing / IoT Sound Art

### A. ESP32 Sensor to OSC (Proximity / Light)
*An ESP32 with an ultrasonic sensor sends data over WiFi to trigger Norns.*
* **Simplest Implementation:** **ESPHome** (if you want a dashboard) OR raw **Arduino IDE** with the `WiFiUdp` and `OSC` libraries.
* **How:** Flash ESP32 to connect to Pi's WiFi hotspot. Send OSC packets to Pi's IP (e.g., `/sensor/distance 150`). Pi forwards to Norns.
* **Links:**
  * [recotana's OSC library for ESP32 (GitHub)](https://github.com/recotana/ArdOSC) - *The gold standard for Arduino/ESP OSC.*
  * [ESP32 + Norns integration thread (Lines Forum)](https://llllllll.co/t/esp32-wifi-osc-to-norns/33454)

### B. ESP32 as a Lo-Fi Streaming Microphone
*Hide a cheap ESP32 in a room to stream ambient audio to the Pi over WiFi.*
* **Simplest Implementation:** Use the **`ESP32-audioI2S`** library by bitluni.
* **How:** Wire an I2S MEMS mic to the ESP32. Stream PCM audio via UDP to the Pi. On the Pi, use `netcat` (nc) to pipe the UDP stream into a Pure Data `[netsend~]` or directly into `sox` for recording.
* **Links:**
  * [Bitluni ESP32 I2S Audio projects (GitHub)](https://github.com/bitluni/ESP32Audio2I2S)

### C. ESP32 Driving Solenoids (Physical Rhythm)
*Pi analyzes a beat from Norns, tells ESP32 to hit physical objects.*
* **Simplest Implementation:** Pi runs a Python script using `pyo` (Python audio library) to detect transients. On detection, Python sends OSC to ESP32. ESP32 triggers a relay/MOSFET connected to a solenoid.
* **Links:**
  * [pyo Audio Library (for transient detection)](http://ajaxsoundstudio.com/software/pyo/)
  * [Standard ESP32 Solenoid tutorial (Arduino)](https://learn.adafruit.com/solenoid-circuit/overview)

---

## 5. Recording, Field Work & Microphones

### A. Pi as a Remote-Triggered Field Recorder
*Start/stop recording on the Pi from your phone via the ESP32 network.*
* **Simplest Implementation:** `sox` (Sound eXchange) command line tool triggered by a Python OSC server on the Pi.
* **How:** Write a 20-line Python script using `python-osc`. When it receives `/record/start`, it runs `subprocess.call(["sox", "-d", "output.wav"])`.
* **Links:**
  * [SoX - Swiss Army Knife of Audio](https://sourceforge.net/projects/sox/)
  * [Python-OSC trigger example (GitHub)](https://github.com/attwad/python-osc#example-server)

### B. Live Vocoder (Mic -> Organelle -> Norns)
* **Simplest Implementation:** Plug a mic into the Organelle's audio input. Run the Organelle's stock **"Vocoder"** patch (or a custom Pd patch). Take Organelle audio out -> Norns Audio In. Use Norns **"Meadowlark"** or **"Passersby"** script to apply reverb/delay to the vocoded output.
* **Links:**
  * [Organelle Vocoder Patch reference (C&G Docs)](https://critterandguitari.com/organelle-patches)

---

## 6. Norns + Organelle Specific Synergies

### A. The "Orac" Ecosystem
*Turn Norns and Organelle into a single, unified modular synth environment.*
* **Simplest Implementation:** Install **Orac** on both devices. Orac uses a MIDI networking protocol to link modules across different hardware seamlessly.
* **How:** Norns acts as the host/sequencer. Organelle acts as a satellite DSP module. You route LFOs and oscillators between them as if they were in the same box.
* **Links:**
  * [TheTechnobear/Orac (GitHub)](https://github.com/TheTechnobear/Orac)
  * [Orac for Organelle Guide (Lines Forum)](https://llllllll.co/t/orac-for-organelle-mother/31357)

### B. Norns Step Sequencer -> Organelle Voice
* **Simplest Implementation:** Use Norns script **"Earthsea"** (a grid-based step sequencer). 
* **How:** Connect Norns USB out to Pi USB in, Pi USB out to Organelle. Or, simpler: use a standard USB MIDI hub. Set Earthsea MIDI out to the Organelle. Load the Organelle patch **"PolyPoly"** or **"Hey"**. Norns sequences, Organelle voices.
* **Links:**
  * [Earthsea Script (GitHub)](https://github.com/monome/norns/blob/main/sc/norns/earthsea.lua)
  * [PolyPoly Organelle Patch](https://critterandguitari.com/organelle-patches/poly-poly)

### C. Feedback Loops via Pi (Audio -> Pitch Track -> MIDI -> Audio)
* **Simplest Implementation:** Pure Data on the Pi.
* **How:** 
  1. Organelle Audio Out -> Pi USB Audio In.
  2. Pi Pd patch: `[adc~]` -> `[sigmund~]` (pitch tracking) -> `[mtof]` -> `[osc~]` (sine wave at the detected pitch).
  3. Add a slight delay `[delwrite~]` / `[delread~]` to create an echo effect.
  4. Pi Audio Out -> Norns Audio In (apply Norns reverb) -> Back to Organelle.
* **Links:** [Pure Data Pitch Tracking Tutorial (FLOSS Manual)](https://write.flossmanuals.net/pure-data/analyzing-audio-signals/)

---

## 7. Generative & Installation Art

### A. Python-Driven Generative MIDI Ecosystem
*The Pi runs a Markov Chain or cellular automata script, endlessly generating MIDI for the other devices.*
* **Simplest Implementation:** Python on Patchbox using the **`mido`** library.
* **How:** Write a Python script that generates randomized but musically constrained MIDI notes. Send them out via `mido` to the Norns and Organelle USB ports. Let it run for weeks in a gallery.
* **Links:**
  * [Mido - MIDI Objects for Python (GitHub)](https://github.com/mido/mido)
  * [Example: Generative MIDI with Mido](https://spotlightkid.github.io/mido/mido.html#sending-messages)

### B. Crow + Norns + Pi (Modular Integration)
*If you add a Monome `Crow` module to this rig.*
* **Simplest Implementation:** Connect Crow to Norns via USB. Use the Norns **`crow`** Lua API.
* **How:** Norns Lua script commands Crow to output complex CV envelopes and quantized voltages to your modular. Meanwhile, Pi listens to Norns OSC and records the resulting modular audio. Organelle provides background drone.
* **Links:**
  * [Crow Documentation](https://monome.org/docs/crow/)
  * [norns/crow integration scripts (GitHub)](https://github.com/monome/norns/tree/main/lua/crow)

### C. "Ghost in the Machine" (ESP32 Hidden Sensors)
* **Community Context:** Artists like *Tom Armitage* (Instrummental) and various *LLLlllll.co* forum users have hidden ESP32s inside household objects (kettles, doors) to trigger Norns drones.
* **Simplest Implementation:** ESP32 + standard pushbutton or tilt switch + `OSC` library. 
* **How:** Tape an ESP32 + battery pack under a floorboard. Wire a piece of foil to the GPIO pin as a capacitive touch sensor. When stepped on, ESP32 sends `/touch 1` to Pi -> Pi sends OSC to Norns script **"Drift"** to wake it up.
* **Links:**
  * [ESP32 Capacitive Touch + OSC (Hackster.io)](https://www.hackster.io/)
  * [Lines Forum: Norns in Installations](https://llllllll.co/search?q=norns%20installation)
```