---
type: note
tags:
  - music-gear
  - note
  - research
created: 2026-04-13
---

fAs an AI, I cannot directly send you file attachments (like a `.zip` or `.md` file). However, I have packaged everything into two clean, ready-to-use Markdown code blocks below. 

Here is how to save them as files on your computer in 10 seconds:

**How to save:**
1. Click the **"Copy code"** button in the top right corner of the black box below.
2. Open a basic text editor (Notepad on Windows, TextEdit on Mac - *make sure TextEdit is set to "Make Plain Text"*).
3. Paste the text.
4. Click `File > Save As`.
5. Name the file exactly as `01_Hardware_Networking_Matrix.md` (and the second one `02_Forest_Sound_Art_Installations.md`). The `.md` extension is the important part.

Here are your two files:

***

### File 1: `01_Hardware_Networking_Matrix.md`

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
| **Boot Time & Headless** | Highly optimized for headless boot directly into a specific audio daemon (e.g., Pure Data, recording). | Standard systemd boot; takes longer to reach a ready audio state. |
| **Ecosystem** | Native support for Blokas hardware (soundcards), easy 1-click installers for Pure Data, Reaper, etc. | Standard `apt-get`. You build the ecosystem yourself. |
| **Verdict** | **Use Patchbox.** It saves 10+ hours of Linux sysadmin work and guarantees your Pi 3B won't choke on audio latency. | Only use if you need a very specific, modern Debian library not supported in Patchbox's slightly older base. |

---

## 2. Networking & Routing (OSC/MIDI)

### A. OSC-to-MIDI Bridge (Norns -> Pi -> Organelle)
*The Organelle has no WiFi. Use the Pi as a wireless translator.*
* **Simplest Implementation:** Use `mrpeach/osc` library in Pure Data on the Pi. 
* **How:** Load `[unpackOSC]` in Pd -> route to `[ctlout]` or `[noteout]`. Pd is launched headless at boot via Patchbox.
* **Links:** 
  * [mrpeach Pd libraries (SourceForge)](https://sourceforge.net/projects/pure-data/files/libraries/mrpeach/)
  * [Alternative Python script: python-osc + mido](https://github.com/attwad/python-osc) (easier for non-Pd users to write custom routers).

### B. Wireless Network MIDI (RTPMIDI)
*Send MIDI from an iPad/Laptop over WiFi to the Pi, which forwards it to Norns/Organelle via USB.*
* **Simplest Implementation:** Install `rtpmidi` on Patchbox.
* **Links:** 
  * [Tobias Erichsen's RTPMIDI](https://www.tobias-erichsen.de/software/rtpmidi.html) (The standard for this).
  * [Tutorial: Headless RTPMIDI on Raspberry Pi](https://gist.github.com/geekman/7d29d32a6a3a78e81f64b91150f21857)

### C. Pi as an Audio-to-CV Converter
*Take audio from Norns, extract pitch/envelope, output CV to modular.*
* **Simplest Implementation:** A Pure Data patch using `[sigmund~]` for pitch tracking and `[env~]` for amplitude.
* **How:** Output Pd audio to a DC-coupled USB audio interface (e.g., MOTU, Audiofuse). The DC offset from Pd acts as CV.
* **Links:**
  * [Pure Data FLOSS Manual: Envelopes and Pitch Tracking](https://write.flossmanuals.net/pure-data/envelopes-and-asr/)

---

## 3. Multichannel Audio & Spatial Sound

### A. 8-Channel Ambisonics/Spatializer
*Distribute Norns stereo audio across an 8-channel gallery installation.*
* **Simplest Implementation:** Pure Data with the IEM Ambisonics Library (`iemlib`).
* **How:** Plug an 8-channel USB interface into the Pi. Run a Pd patch that takes Norns stereo input, pans it in a 3D space using `[iemmatrix]`, and outputs to 8 channels.
* **Links:**
  * [IEM Pd Libraries (GitLab)](https://git.iem.at/pd/iemlib)
  * [Spatial Audio coding in Pd (Research Paper/Examples)](https://iem.at/research/spatial-audio/)

### B. Headless Multitrack Mixing & Recording
*Record Norns and Organelle on separate tracks automatically.*
* **Simplest Implementation:** Non-Mixer and Non-Timeline (or Ardour headless) on Patchbox.
* **How:** Patchbox has a 1-click installer for Non-Daw. Route Norns (USB Audio 1) and Organelle (USB Audio 2) into separate Non-Mixer channels. Record via OSC commands from Norns.
* **Links:**
  * [Non-DAW / Non-Mixer (GitHub)](https://github.com/non-non/non)
  * [Ardour Headless Operation Guide](https://manual.ardour.org/running-ardour/using-ardour-without-a-gui/)

---

## 4. ESP32 & Physical Computing / IoT Sound Art

### A. ESP32 Sensor to OSC (Proximity / Light)
*An ESP32 with an ultrasonic sensor sends data over WiFi to trigger Norns.*
* **Simplest Implementation:** ESPHome (if you want a dashboard) OR raw Arduino IDE with the `WiFiUdp` and `OSC` libraries.
* **How:** Flash ESP32 to connect to Pi's WiFi hotspot. Send OSC packets to Pi's IP (e.g., `/sensor/distance 150`). Pi forwards to Norns.
* **Links:**
  * [recotana's OSC library for ESP32 (GitHub)](https://github.com/recotana/ArdOSC) - The gold standard for Arduino/ESP OSC.
  * [ESP32 + Norns integration thread (Lines Forum)](https://llllllll.co/t/esp32-wifi-osc-to-norns/33454)

### B. ESP32 as a Lo-Fi Streaming Microphone
*Hide a cheap ESP32 in a room to stream ambient audio to the Pi over WiFi.*
* **Simplest Implementation:** Use the `ESP32-audioI2S` library by bitluni.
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
* **Simplest Implementation:** Plug a mic into the Organelle's audio input. Run the Organelle's stock "Vocoder" patch (or a custom Pd patch). Take Organelle audio out -> Norns Audio In. Use Norns "Meadowlark" or "Passersby" script to apply reverb/delay to the vocoded output.
* **Links:**
  * [Organelle Vocoder Patch reference (C&G Docs)](https://critterandguitari.com/organelle-patches)

---

## 6. Norns + Organelle Specific Synergies

### A. The "Orac" Ecosystem
*Turn Norns and Organelle into a single, unified modular synth environment.*
* **Simplest Implementation:** Install Orac on both devices. Orac uses a MIDI networking protocol to link modules across different hardware seamlessly.
* **How:** Norns acts as the host/sequencer. Organelle acts as a satellite DSP module. You route LFOs and oscillators between them as if they were in the same box.
* **Links:**
  * [TheTechnobear/Orac (GitHub)](https://github.com/TheTechnobear/Orac)
  * [Orac for Organelle Guide (Lines Forum)](https://llllllll.co/t/orac-for-organelle-mother/31357)

### B. Norns Step Sequencer -> Organelle Voice
* **Simplest Implementation:** Use Norns script "Earthsea" (a grid-based step sequencer). 
* **How:** Connect Norns USB out to Pi USB in, Pi USB out to Organelle. Or, simpler: use a standard USB MIDI hub. Set Earthsea MIDI out to the Organelle. Load the Organelle patch "PolyPoly" or "Hey". Norns sequences, Organelle voices.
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
* **Simplest Implementation:** Python on Patchbox using the `mido` library.
* **How:** Write a Python script that generates randomized but musically constrained MIDI notes. Send them out via `mido` to the Norns and Organelle USB ports. Let it run for weeks in a gallery.
* **Links:**
  * [Mido - MIDI Objects for Python (GitHub)](https://github.com/mido/mido)
  * [Example: Generative MIDI with Mido](https://spotlightkid.github.io/mido/mido.html#sending-messages)

### B. Crow + Norns + Pi (Modular Integration)
*If you add a Monome Crow module to this rig.*
* **Simplest Implementation:** Connect Crow to Norns via USB. Use the Norns `crow` Lua API.
* **How:** Norns Lua script commands Crow to output complex CV envelopes and quantized voltages to your modular. Meanwhile, Pi listens to Norns OSC and records the resulting modular audio. Organelle provides background drone.
* **Links:**
  * [Crow Documentation](https://monome.org/docs/crow/)
  * [norns/crow integration scripts (GitHub)](https://github.com/monome/norns/tree/main/lua/crow)

### C. "Ghost in the Machine" (ESP32 Hidden Sensors)
* **Community Context:** Artists like Tom Armitage (Instrummental) and various LLLlllll.co forum users have hidden ESP32s inside household objects (kettles, doors) to trigger Norns drones.
* **Simplest Implementation:** ESP32 + standard pushbutton or tilt switch + OSC library. 
* **How:** Tape an ESP32 + battery pack under a floorboard. Wire a piece of foil to the GPIO pin as a capacitive touch sensor. When stepped on, ESP32 sends `/touch 1` to Pi -> Pi sends OSC to Norns script "Drift" to wake it up.
* **Links:**
  * [ESP32 Capacitive Touch + OSC (Hackster.io)](https://www.hackster.io/)
  * [Lines Forum: Norns in Installations](https://llllllll.co/search?q=norns%20installation)
```

***

### File 2: `02_Forest_Sound_Art_Installations.md`

```markdown
# Forest Sound Art: Accessible Remote Installations
## Using Pi 3B, Norns, Organelle, and ESP32s off the grid

Creating art in a remote forest presents three massive constraints: **Power** (solar/batteries), **Connectivity** (no internet/WiFi), and **Accessibility** (tech-illiterate participants, no screens, weather). 

Your rig solves this. The **Pi 3B becomes a localized WiFi router and data-logger**, the **ESP32s become rugged, battery-powered sensor nodes**, and the **Norns/Organelle become the interpretive sound engines** hidden safely in a weatherproof box.

Here are 5 accessible, off-grid installation concepts using your exact hardware, requiring zero apps, zero screens, and zero technical knowledge from the participant.

---

## The Infrastructure (The Foundation for all examples)
Before the art, you must build the "Hub":
1.  **Power:** A 12V solar panel + deep cycle battery + a 5V step-down converter for the Pi/Norns/Organelle.
2.  **The Network:** Flash the Pi 3B’s SD card with Patchbox OS. Install `hostapd` and `dnsmasq`. The Pi now broadcasts a localized WiFi SSID (e.g., `Forest-Sound`) with *no password*. It does not need the internet.
3.  **Weatherproofing:** Place the Pi, Norns, Organelle, and a 12v amp + speakers inside a Pelican case with holes for passive cooling and solar cables. 

---

## 1. "The Shadow Path" (Passive Participation)
*People alter the soundscape simply by walking on a trail, without touching anything.*

*   **The Experience:** Hikers walk down a path. Unknowingly, their bodies cast shadows over hidden sensors. As they walk, the ambient forest drone shifts pitch, and hidden speakers play soft, localized "footstep" sounds that follow them.
*   **The Architecture:** 
    *   Bury 3x **ESP32s** along the trail in waterproof Tupperware, powered by small solar garden lights. Attach **LDRs (Light Dependent Resistors)** to the top.
    *   ESP32s connect to the Pi’s local WiFi and constantly send OSC: `/sensor/1 450` (light value).
*   **The Sound:** 
    *   **Patchbox (Pure Data):** Receives light values. If the value drops suddenly (a shadow), Pd triggers a short percussive sound and sends a pitch-change MIDI note to the Organelle.
    *   **Organelle:** Runs a slow-evolving drone patch (e.g., *Heavy Lidded*). It shifts key based on how many people are on the path.
    *   **Norns:** Runs a granular buffer of pre-recorded forest floor sounds (crunching leaves), triggered by the Pi.
*   **The Data:** The Pi logs a `.csv` file with timestamps of every shadow. You later map this data to see peak hiking times and crowd clustering.

---

## 2. "The Moss Altar" (Primal/Tactile Interaction)
*Using the most basic human instinct: touching something soft.*

*   **The Experience:** Deep in the woods, hikers find a mossy log with a single, beautiful stone resting on it. Next to it, a small wooden sign reads: *"Touch the moss."* When they touch it, a warm chord swells from the trees.
*   **The Architecture:**
    *   An **ESP32** is hidden *inside* the hollowed-out log. A simple copper wire is pushed up through the moss. 
    *   The ESP32 uses its internal `touchRead()` capacitive sensing. When a human hand bridges the moss and the copper, it sends OSC to the Pi: `/touch 1`.
*   **The Sound:**
    *   **Patchbox (Pure Data):** Acts as the delay/decay manager. When it gets `/touch 1`, it sends a MIDI Note-On to Norns, and a CC value to the Organelle.
    *   **Norns:** Runs *Passersby* (or a custom soft-synth script). It plays a lush, major chord that fades out over 10 seconds.
    *   **Organelle:** Runs a filter patch that opens up, letting the Norns chord sound "wider."
*   **The Data:** The Pi logs the duration of the touch. Did people just poke it and run? Or did they leave their hand there for a minute?

---

## 3. "The Echo Chamber" (Vocal/Acoustic Interaction)
*People discover a hollow tube or PVC pipe and instinctively speak into it.*

*   **The Experience:** A 4-foot PVC pipe sticks out of the ground at an angle, looking like a drain or a speaking tube. A laminated sign says: *"Speak to the forest."* When they whisper or shout into it, the forest repeats their words back to them, heavily mutated into bird-like sounds or deep rumbles.
*   **The Architecture:**
    *   A cheap USB microphone is mounted inside the pipe, connected directly to the **Pi 3B** via a long USB extender cable.
*   **The Sound:**
    *   **Patchbox (Pure Data):** Pd constantly listens to the mic. It uses `[env~]` to detect when someone is speaking (ignoring wind). When audio is detected, Pd routes the live audio out to the **Norns** via USB audio, while simultaneously sending an OSC "gate" signal.
    *   **Norns:** Runs *Meadowlark* (delay/reverb) or a custom script that live-loops the voice, reverses it, and pitches it down.
    *   **Organelle:** Acts as a side-chain compressor or rhythmic gate, chopping the spoken words into a staccato forest beat.
*   **The Data:** The Pi uses `sox` to record *only* the moments when people speak. You end up with an album of isolated, whispered secrets from strangers in the woods.

---

## 4. "The Offering" (Smartphone Interaction, No App Required)
*Allowing people to use the one piece of tech they already carry: their phone.*

*   **The Experience:** Hikers find a small wooden box mounted to a tree. Inside is a laminated QR code and instructions: *"Connect to WiFi: 'Forest-Spirit'. Open your browser. Go to 192.168.4.1. Make an offering."* They connect, a beautiful, minimalist webpage loads (hosted by the Pi), with three buttons: *Wind*, *Rain*, *Thunder*.
*   **The Architecture:**
    *   **Patchbox OS:** Runs a lightweight Python web server (Flask). The HTML page features three large buttons.
    *   When a button is clicked, JavaScript on the page sends an HTTP POST request to the Pi.
*   **The Sound:**
    *   **Patchbox (Python):** The Flask server receives the POST request and immediately runs an OSC send command to Norns: `/play wind`.
    *   **Norns:** Has a custom Lua script listening for those specific OSC paths. It triggers corresponding samples or synthesis techniques.
*   **The Data:** Flask logs the IP address (identifying unique phones) and which button they pressed. You can visualize this as a graph: *Do people prefer Wind, Rain, or Thunder?*

---

## 5. "The Weather Choir" (Autonomous Generative Art)
*No human interaction required; humans are just the audience.*

*   **The Experience:** As the sun sets, the temperature drops, and the humidity rises, the forest starts "singing" a complex, shifting choir of voices. The weather dictates the music.
*   **The Architecture:**
    *   One **ESP32** is mounted in the canopy with a **BME280 sensor** (Temperature, Humidity, Pressure). It constantly beams these 3 values via OSC to the Pi every 5 seconds.
*   **The Sound:**
    *   **Patchbox (Pure Data):** Maps the data musically. E.g., Humidity (0-100) maps to MIDI Velocity (0-127). Temperature maps to MIDI Scale/Key selection.
    *   **Organelle:** Receives the MIDI notes. Runs a polyphonic vocal-synth patch (like *Poly Poly* or a custom formant synth). As humidity rises, the voices get louder.
    *   **Norns:** Receives the pressure data via OSC. Uses it to control the rate of a looping granular texture, acting as the "breath" of the choir.
*   **The Data:** The Pi merges the weather data with a timestamped log of every MIDI note sent to the Organelle. You can publish a "score" of the installation—a piece of sheet music that was entirely written by the weather.

---

## Post-Installation: What do you do with the Data?
Because the Pi is running Patchbox and logging everything, when you pull the SD card at the end of the summer, you don't just have audio files. You have:

1.  **Sonification:** Take the `.csv` of shadow data (Idea 1) and feed it back into a Pure Data patch to create a studio track based *only* on how people moved.
2.  **Data Visualization:** Feed the timestamped touch data (Idea 2) into a free tool like Google Looker Studio or Tableau to create a beautiful "Heatmap" of human engagement in the forest for your gallery exhibition.
3.  **The Secret Album:** Take the recordings of people whispering into the pipe (Idea 3), run them through Norns one last time in your studio, and press a limited-edition vinyl record of "The Voices of the Forest," sending copies to the park rangers who helped you.
```