---
type: note
tags:
  - music-gear
  - note
created: 2026-05-06
---

# Installing EYESY on a Raspberry Pi 3B with Patchbox OS

A step-by-step guide to running Critter & Guitari's EYESY video synthesizer on a stock Raspberry Pi 3B using Patchbox OS, with a USB MIDI controller for hands-on control.

> EYESY is a Raspberry Pi-based audio/MIDI-reactive video synthesizer made by Critter & Guitari. The official firmware ships on their hardware, but [okyeron's port](https://github.com/okyeron/EYESY_OS_for_RasPi) adapts it to run on a regular Pi. This guide combines that port with Patchbox OS, a Raspberry Pi OS variant pre-tuned for low-latency audio.

## What you'll need

- Raspberry Pi 3B (or 3B+)
- microSD card, 16GB or larger — a quality card matters here (SanDisk Industrial or Samsung Pro Endurance recommended; cheap cards die quickly on Pis)
- USB audio interface, Pisound HAT, or AudioInjector — the Pi 3 has no audio input on board
- Class-compliant USB MIDI controller
- HDMI display
- Power supply rated for 2.5A or higher
- Ethernet cable (recommended for first-time setup)

## Why Patchbox OS

Patchbox OS is Blokas's Raspberry Pi OS variant pre-configured for audio work. It ships with a real-time kernel, JACK preconfigured, audio group permissions sorted, and a first-run wizard that handles audio routing. It's the same OS family the Pisound HAT is built around, and it sidesteps a lot of the audio tuning steps you'd otherwise do by hand.

There's one catch: the EYESY deploy script and its systemd units are hardcoded to a user named `pi`, while Patchbox's default user is `patch`. We'll create a `pi` user manually before installing.

---

## 1. Flash Patchbox OS

Download the latest image from [blokas.io/patchbox-os](https://blokas.io/patchbox-os/) and flash it with Raspberry Pi Imager. Use the "Use custom" option and point it at the Patchbox `.img.xz` file.

Before ejecting the SD card, mount the boot partition on your computer and create an empty file named exactly `ssh` (no extension) at the root. This enables SSH on first boot, which saves headaches if HDMI doesn't cooperate.

On macOS or Linux:

```bash
touch /Volumes/boot/ssh
```

On Windows: right-click in the boot drive → New → Text Document, rename to `ssh` with no `.txt` extension.

## 2. First boot and the Patchbox wizard

Plug in network (Ethernet is easiest for setup), power on the Pi, and wait about 60 seconds. SSH in:

```bash
ssh patch@patchbox.local
```

The default password is `blokas`. The Patchbox configuration wizard launches automatically on first login. Walk through it and:

- Change the default password when prompted
- Set hostname to whatever you like (e.g. `eyesy`)
- Configure Wi-Fi if you're not on Ethernet
- Pick your sound card under audio config — Patchbox handles the ALSA `default` device assignment for you, which is exactly what EYESY needs
- Set audio module to "none" when asked which to autoload — we don't want it auto-launching Pure Data patches; EYESY manages its own

If the wizard exits or you want to re-run it later, just type `patchbox`.

## 3. Create the `pi` user

This step is critical. The EYESY deploy script and systemd units expect a user named `pi`:

```bash
sudo adduser pi
sudo usermod -aG sudo,audio,video,gpio,i2c,spi,plugdev,netdev,input pi
```

Set a password when prompted. Then log out and back in as `pi`:

```bash
exit
ssh pi@<hostname-or-ip>.local
```

Do everything from here on as the `pi` user.

## 4. Install a desktop environment

The EYESY README explicitly notes that Lite installations don't work — Pygame needs a display server. The lightest workable desktop:

```bash
sudo apt update
sudo apt install -y raspberrypi-ui-mods lxde-core lightdm xserver-xorg
```

This pulls in roughly 500MB of packages. Reboot:

```bash
sudo reboot
```

After reboot the Pi should boot to a desktop on HDMI. If it boots to a console instead, enable graphical login:

```bash
sudo systemctl set-default graphical.target
sudo systemctl enable lightdm
```

Configure auto-login as `pi` so the desktop comes up without intervention:

```bash
sudo raspi-config
```

Navigate to System Options → Boot/Auto Login → Desktop Autologin.

## 5. Sound card sanity check

Confirm your audio interface is the default ALSA device:

```bash
arecord -l
```

Your card should be listed as card 0. If it isn't, edit the boot config and disable on-board audio:

```bash
sudo nano /boot/config.txt
```

Comment out the audio line:

```
#dtparam=audio=on
```

Save, reboot, and check `arecord -l` again. If you're using a Pisound HAT, the Patchbox wizard already handled this — skip the edit.

## 6. Install EYESY

SSH back in as `pi`, then:

```bash
cd ~
git clone https://github.com/okyeron/EYESY_OS_for_RasPi.git Eyesy
cd Eyesy
./deploy.sh
```

This is the slow part. It pulls in Pure Data, Python dependencies, and a chunk of system packages — roughly 700MB of downloads, 20–40 minutes on a Pi 3B. **Do not unplug the Pi while this runs.** Hard power-offs during install are the most common cause of corrupted SD cards. When it finishes, reboot.

## 7. JACK considerations

Patchbox runs JACK by default for low-latency audio routing. EYESY's audio engine uses ALSA directly through Pure Data, which can clash with JACK holding the audio device.

The simplest fix is to disable JACK:

```bash
sudo systemctl stop jack
sudo systemctl disable jack
```

Or use the Patchbox menu: run `patchbox` → service → jack → disable.

Routing EYESY through JACK is possible but requires modifying its Pure Data patch, and isn't worth the trouble unless you're already comfortable with PD. For first-time setup, just disable JACK — you can re-enable it later.

## 8. MIDI controller setup

USB MIDI is essentially plug-and-play on the EYESY port, but for reliable routing across reboots, install `amidiauto`:

```bash
sudo apt install -y amidiauto
```

Edit the config:

```bash
sudo nano /etc/amidiauto.conf
```

Add a permissive rule so any MIDI input gets routed to Pure Data:

```
[allow]
* <-> *
```

Reboot, plug in your controller, and verify with:

```bash
aconnect -l
```

You should see your controller and Pure Data both listed.

### EYESY MIDI CC map

Map your controller's knobs and buttons to these CCs on channel 1:

| CC | Function |
|---|---|
| 21–24 | Knobs 1–4 (mode parameters) |
| 25 | Knob 5 (background color) |
| 26 | Scene select (61–63 prev, 65–67 next) |
| 27 | Save / delete (long hold) |
| 28 | Auto-clear toggle |
| 29 | Mode select (61–63 prev, 65–67 next) |
| 30 | Take screenshot |
| 31 | Info display |
| 32 | Send trigger |
| 33 | Shift |
| 34 | Input gain (buggy — leave alone) |
| 35 | Trigger source |

For the four parameter knobs, use absolute mode (0–127). The prev/next convention on CC 26 and 29 is designed to play nicely with relative encoders and Korg-style CC keys.

## 9. Start it and test

```bash
~/Eyesy/start_web.sh
```

Open a browser on any device on your network and go to `http://<hostname>.local:8080/` (or the Pi's IP at `:8080`). Hit Start in the web editor — you should see visuals on the HDMI output. Twist a knob on your controller and the active mode should respond.

To auto-start on boot, edit rc.local:

```bash
sudo nano /etc/rc.local
```

Add this line before `exit 0`:

```
su - pi -c '/home/pi/Eyesy/start_web.sh' &
```

---

## Patchbox-specific gotchas

- **The wizard re-runs on every boot until you complete it.** Make sure you finish it the first time, otherwise the deploy script can fail mid-install.
- **JACK auto-restarts** if you re-enable a Patchbox audio module later. If MIDI or audio mysteriously stops working, check `systemctl status jack` first.
- **Patchbox uses a custom RT kernel.** If you ever run `apt full-upgrade` and the kernel changes, audio behavior might shift. Once you have a working setup, take a snapshot of the SD card.

## Troubleshooting

**Black screen after `start_web.sh`**: the video engine isn't running yet. Open the web editor at `:8080` and click Start there.

**Audio-reactive modes look dead**: confirm your sound card is card 0 with `arecord -l`, and check input level. Also confirm JACK is disabled.

**MIDI not responding**: run `aseqdump -p <client:port>` (find the port with `aconnect -l`) to confirm raw CC messages are reaching the Pi. If nothing arrives, the controller isn't being routed — check `amidiauto` is running.

**SSH stops working after a reboot**: usually an mDNS hiccup, not SSH itself. Find the Pi's IP from your router's connected devices list and SSH directly to that. If that times out too, the SD card may have been corrupted by an unclean shutdown — pull it, mount on another machine, and either run `fsck` or reflash.

**Always shut down cleanly** with `sudo shutdown -h now` before pulling power. Wait for the green LED to stop blinking. Hard power-offs corrupt SD cards.

## References

- okyeron's EYESY port: https://github.com/okyeron/EYESY_OS_for_RasPi
- Critter & Guitari EYESY manual: https://www.critterandguitari.com/manual?m=EYESY_Manual
- Patchbox OS: https://blokas.io/patchbox-os/
- Blokas community guide (Pi 4 + Pisound, mostly applicable to Pi 3B): https://community.blokas.io/t/eyesy-on-raspi4-w-pisound-step-by-step-guide/2936
