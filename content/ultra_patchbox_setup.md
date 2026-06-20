---
type: note
tags:
  - music-gear
  - note
created: 2026-06-20
---

# ultra_patchbox_setup

_Converted from `ultra_patchbox_setup.pdf`_

RaspiaAudio ULTRA+ on Patchbox OS
 Setup guide for Raspberry Pi 3B with JACK audio
Overview
This guide covers setting up the RaspiaAudio MIC ULTRA+ audio HAT (WM8960 codec) with Patchbox OS on a
Raspberry Pi 3B, including configuring JACK for low-latency audio. The key challenge is that the upstream
kernel WM8960 driver in kernel 6.6.x does not correctly configure the MCLK, requiring a custom device tree
overlay.
Prerequisites
Before starting, make sure you have:
 Raspberry Pi 3B with Patchbox OS installed and booted
 RaspiaAudio MIC ULTRA+ HAT physically attached to the GPIO header
 SSH access or keyboard/monitor connected
 Internet connection on the Pi
Step 1 — Install the Waveshare WM8960 Driver
The built-in kernel driver has an MCLK bug. Install the Waveshare DKMS driver first (even though it won't
compile, the install script copies a useful overlay file):
sudo apt-get install -y git raspberrypi-kernel-headers
git clone https://github.com/waveshare/WM8960-Audio-HAT
cd WM8960-Audio-HAT
sudo ./install.sh
sudo reboot
Note: The DKMS build will fail on kernel 6.6.x — this is expected. Continue anyway.
Step 2 — Install the Custom Device Tree Overlay
The fix is a custom overlay that correctly wires up the MCLK. Run this entire block to create and install it:
cat << 'EOF' > /tmp/wm8960-soundcard.dts
/dts-v1/;
/plugin/;
/ {
    compatible = "brcm,bcm2835";
    fragment@0 {
        target = <&i2s_clk_producer>;
        __overlay__ { status = "okay"; };
    };


    fragment@1 {
        target-path = "/";
        __overlay__ {
            wm8960_mclk: wm8960_mclk {
                compatible = "fixed-clock";
                #clock-cells = <0>;
                clock-frequency = <12288000>;
            };
        };
    };
    fragment@2 {
        target = <&i2c1>;
        __overlay__ {
            #address-cells = <1>;
            #size-cells = <0>;
            status = "okay";
            wm8960: wm8960@1a {
                compatible = "wlf,wm8960";
                reg = <0x1a>;
                #sound-dai-cells = <0>;
                clocks = <&wm8960_mclk>;
                clock-names = "mclk";
                wlf,shared-lrclk;
            };
        };
    };
    fragment@3 {
        target = <&sound>;
        __overlay__ {
            compatible = "simple-audio-card";
            simple-audio-card,format = "i2s";
            simple-audio-card,name = "wm8960-soundcard";
            status = "okay";
            simple-audio-card,widgets =
                "Microphone", "Mic Jack",
                "Line", "Line In",
                "Line", "Line Out",
                "Speaker", "Speaker",
                "Headphone", "Headphone Jack";
            simple-audio-card,routing =
                "Headphone Jack", "HP_L",
                "Headphone Jack", "HP_R",
                "Speaker", "SPK_LP",
                "Speaker", "SPK_LN",
                "LINPUT1", "Mic Jack",
                "RINPUT1", "Mic Jack";
            simple-audio-card,cpu {
                sound-dai = <&i2s_clk_producer>;
            };
            simple-audio-card,codec {
                sound-dai = <&wm8960>;
                clocks = <&wm8960_mclk>;
            };
        };
    };
};
EOF


dtc -@ -I dts -O dtb -o /tmp/wm8960-soundcard.dtbo /tmp/wm8960-soundcard.dts
sudo cp /tmp/wm8960-soundcard.dtbo /boot/firmware/overlays/wm8960-soundcard.dtbo
Step 3 — Configure /boot/firmware/config.txt
Edit the boot config to load the overlay correctly and disable conflicting audio drivers:
sudo nano /boot/firmware/config.txt
Make sure the file contains exactly these lines (remove any duplicate wm8960 or audio entries):
dtparam=i2c_arm=on
dtparam=i2s=on
dtparam=audio=off
camera_auto_detect=1
display_auto_detect=1
auto_initramfs=1
max_framebuffers=2
disable_fw_kms_setup=1
arm_64bit=1
disable_overscan=1
arm_boost=1
dtoverlay=wm8960-soundcard
[cm4]
otg_mode=1
[all]
dtoverlay=i2s-mmap
Save with Ctrl+X → Y → Enter, then reboot:
sudo reboot
Step 4 — Disable the wm8960-soundcard Service
The Waveshare install script adds a systemd service that can hold the audio device. Disable it:
sudo systemctl stop wm8960-soundcard
sudo systemctl disable wm8960-soundcard
Step 5 — Load the ALSA Preset
The WM8960 codec comes up muted after boot. Load a preset to initialise it, and create a systemd service so
this happens automatically before JACK starts:
wget -O /tmp/headphones.alsa \
  https://raw.githubusercontent.com/RASPIAUDIO/ULTRA/refs/heads/main/headphones.alsa
sudo alsactl --file /tmp/headphones.alsa restore
sudo cp /tmp/headphones.alsa /etc/wm8960.alsa
Create the init service:
sudo nano /etc/systemd/system/wm8960-init.service
Paste this content:
[Unit]
Description=Initialize WM8960 ALSA state
Before=jack.service


After=sound.target
[Service]
Type=oneshot
ExecStart=/usr/sbin/alsactl --file /etc/wm8960.alsa restore
RemainAfterExit=yes
[Install]
WantedBy=multi-user.target
sudo systemctl daemon-reload
sudo systemctl enable wm8960-init.service
sudo systemctl start wm8960-init.service
Step 6 — Configure JACK in Patchbox
Run the Patchbox configuration wizard and point JACK at the WM8960:
sudo patchbox
Navigate to jack → reconfigure. When asked to pick a sound card, select wm8960-soundcard. Use these
settings:
Sample rate:  48000
Buffer size:  512
Periods:      3
Step 7 — Verify Everything Works
sudo systemctl status jack.service
jack_lsp
You should see JACK active and these ports:
system:capture_1
system:capture_2
system:playback_1
system:playback_2
system:midi_capture_1
system:midi_playback_1
Copying Setup to Additional Pis
Once one Pi is working, you can copy the custom overlay to additional Pis without repeating all the steps. Run
these commands from your local machine:
On your local machine — copy the overlay from the working Pi:
scp patch@<working-pi-hostname>:/boot/firmware/overlays/wm8960-soundcard.dtbo \
    ./wm8960-soundcard.dtbo
Copy to each new Pi:
scp wm8960-soundcard.dtbo patch@<new-pi-hostname>:/tmp/
ssh patch@<new-pi-hostname>


On each new Pi — run this full setup block:
# Install Waveshare driver (for overlay files, build failure is OK)
sudo apt-get install -y git raspberrypi-kernel-headers
git clone https://github.com/waveshare/WM8960-Audio-HAT
cd WM8960-Audio-HAT && sudo ./install.sh
# Install the working overlay from the first Pi
sudo cp /tmp/wm8960-soundcard.dtbo /boot/firmware/overlays/wm8960-soundcard.dtbo
# Disable the Waveshare service
sudo systemctl stop wm8960-soundcard
sudo systemctl disable wm8960-soundcard
# Download and save the ALSA preset
wget -O /tmp/headphones.alsa \
  https://raw.githubusercontent.com/RASPIAUDIO/ULTRA/refs/heads/main/headphones.alsa
sudo cp /tmp/headphones.alsa /etc/wm8960.alsa
# Create the ALSA init service
sudo tee /etc/systemd/system/wm8960-init.service << 'EOF'
[Unit]
Description=Initialize WM8960 ALSA state
Before=jack.service
After=sound.target
[Service]
Type=oneshot
ExecStart=/usr/sbin/alsactl --file /etc/wm8960.alsa restore
RemainAfterExit=yes
[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable wm8960-init.service
sudo reboot
After rebooting, run sudo patchbox and configure JACK as in Step 6 above (wm8960-soundcard, 48000Hz,
buffer 512, periods 3).
Troubleshooting
Card not showing up after boot
aplay -l
dmesg | grep -i wm8960 | tail -10
Look for 'No MCLK configured' — means the overlay isn't loading. Check config.txt for duplicate entries.
JACK fails to start
journalctl -u jack.service -n 40 --no-pager
'cannot configure capture channel' means the ALSA preset didn't load. Run: sudo systemctl start
wm8960-init.service


Device or resource busy
sudo fuser /dev/snd/*
ps aux | grep <PID>
Usually means JACK is already running and holding the device — which is actually fine.
jack_lsp: cannot connect to server
sudo systemctl status jack.service
If JACK is active but jack_lsp fails without sudo, add your user to the audio group: sudo usermod -aG audio patch
Generated from a live debugging session — May 2026
