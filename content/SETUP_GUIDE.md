---
type: note
tags:
  - music-gear
  - note
created: 2026-05-19
---

# RaspiAudio Ultra + Pi Zero 2 W H + PiSugar — Setup Guide

## Hardware Summary
| Component | Detail |
|---|---|
| Pi Zero 2 W H | Pre-soldered header, quad-core 1GHz, 512MB RAM |
| RaspiAudio Ultra HAT | WM8960, GPIO23=Button, GPIO25=LED, Card 0 |
| PiSugar | Connects via pogo pins on bottom — no GPIO conflict |

## GPIO Pinout (confirmed from RaspiAudio official docs)
| GPIO | PIN | Function |
|---|---|---|
| GPIO23 | PIN16 | Button (active-low, external pull-up on HAT) |
| GPIO25 | PIN22 | LED (active-high, HIGH=on) |

---

## Step 1 — Flash the OS

On your Windows PC:

1. Download Raspberry Pi Imager from raspberrypi.com
2. Open Imager:
   - Choose Device → Raspberry Pi Zero 2 W
   - Choose OS → Raspberry Pi OS Lite (64-bit)
   - Choose Storage → your SD card
3. Click Next → Edit Settings:
   - Hostname: `pizero`
   - Username: `patch` (match your Pi 3B for consistency)
   - Password: your choice
   - WiFi SSID and password
   - Services tab → Enable SSH
4. Save → Yes → flash

Insert SD card, power on, wait 60 seconds, then SSH in:
```bash
ssh patch@pizero.local
```

---

## Step 2 — System update

```bash
sudo apt update && sudo apt upgrade -y
```

---

## Step 3 — Install RaspiAudio Ultra driver

```bash
sudo wget -O /usr/share/keyrings/raspiaudio.gpg https://raspiaudio.com/raspiaudio.gpg
echo "deb [signed-by=/usr/share/keyrings/raspiaudio.gpg] https://raspiaudio.com/repo/ $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/raspiaudio.list
sudo apt update
sudo apt install -y audio-conf
sudo audio-conf
```

When prompted, select **ULTRA**. Then reboot:
```bash
sudo reboot
```

SSH back in and verify the card is recognised:
```bash
arecord -l
```
You should see: `card 0: wm8960soundcard [wm8960-soundcard]`

---

## Step 4 — Set default audio device

```bash
sudo nano /etc/asound.conf
```

Paste:
```
pcm.!default {
    type hw
    card 0
}
ctl.!default {
    type hw
    card 0
}
```
Save with Ctrl+O, Enter, Ctrl+X.

---

## Step 5 — Install PiSugar power manager (optional but recommended)

Gives you battery level, safe shutdown, and web UI on port 8421:
```bash
wget https://cdn.pisugar.com/release/pisugar-power-manager.sh
bash pisugar-power-manager.sh -c release
```

Select your PiSugar model when prompted.
Check it at: http://pizero.local:8421

---

## Step 6 — Install Python dependencies

```bash
sudo apt install -y python3-pip ffmpeg espeak
pip install RPi.GPIO sounddevice soundfile numpy --break-system-packages --timeout 120
```

---

## Step 7 — Install the recorder script

```bash
nano ~/raspiaudio_recorder.py
```

Paste the contents of `raspiaudio_recorder.py`, save with Ctrl+O, Enter, Ctrl+X.

Test it:
```bash
python3 ~/raspiaudio_recorder.py
```

LED should flash twice and speaker should say "Recorder ready".

---

## Step 8 — Enable recorder at boot

```bash
sudo nano /etc/systemd/system/recorder.service
```

Paste:
```ini
[Unit]
Description=RaspiAudio Recorder
After=sound.target

[Service]
ExecStart=/usr/bin/python3 /home/patch/raspiaudio_recorder.py
WorkingDirectory=/home/patch
Restart=on-failure
RestartSec=5
User=patch

[Install]
WantedBy=multi-user.target
```

Save, then enable:
```bash
sudo systemctl daemon-reload
sudo systemctl enable recorder
sudo systemctl start recorder
sudo systemctl status recorder
```

---

## Step 9 — Install web player (optional)

```bash
pip install flask --break-system-packages
nano ~/server.py
```

Paste server.py contents, save, then:

```bash
sudo nano /etc/systemd/system/recorder-web.service
```

Paste:
```ini
[Unit]
Description=RaspiAudio Web Player
After=network.target

[Service]
ExecStart=/usr/bin/python3 /home/patch/server.py
WorkingDirectory=/home/patch
Restart=on-failure
User=patch

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable recorder-web
sudo systemctl start recorder-web
```

Open in browser: http://pizero.local:8080

---

## Step 10 — Set up Samba file share (optional)

```bash
sudo apt install samba -y
sudo nano /etc/samba/smb.conf
```

Add at the bottom:
```ini
[recordings]
path = /home/patch/recordings
browseable = yes
writeable = no
guest ok = no
valid users = patch
```

```bash
sudo smbpasswd -a patch
chmod 755 ~/recordings
sudo systemctl restart smbd
```

Access from Windows: `\\pizero\recordings`

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `Invalid sample rate` | Make sure SAMPLE_RATE = 48000 (WM8960 does not support 44100) |
| `Device or resource busy` | Run `sudo systemctl stop recorder` before testing audio |
| `Error waiting for edge` | Use polling-based button monitor (already in script) |
| Button not working | Verify GPIO23 with `gpio readall` |
| LED not working | Test with `python3 -c "import RPi.GPIO as GPIO; GPIO.setmode(GPIO.BCM); GPIO.setup(25, GPIO.OUT); GPIO.output(25, 1); input(); GPIO.cleanup()"` |
| No audio captured | Check alsamixer — F6 select wm8960, F4 capture, raise ADC PCM level |
| Line-in false triggering | Raise LINE_IN_THRESHOLD (try 0.1–0.5) |
