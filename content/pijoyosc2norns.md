---
type: note
tags:
  - music-gear
  - note
created: 2026-04-12
---

As an AI, I cannot directly generate a clickable file download link to your computer. However, I have formatted the entire document into a clean code block below. 

**To make this a file:**
1. Click the **"Copy code"** button in the top right corner of the box below.
2. Open a plain text editor on your computer (Notepad on Windows, TextEdit on Mac, or VS Code).
3. Paste the text.
4. Save the file as `norns_pi_integration.md` (make sure it doesn't save as `.txt`).

```markdown
# System Architecture: Raspberry Pi (Patchbox OS) -> Monome Norns Shield XL

## [CONTEXT] Hardware & Network Topology
*   **Source:** Raspberry Pi running Patchbox OS.
*   **Input:** USB Gamepad/Joystick connected to the Pi.
*   **Destination:** Monome Norns Shield XL.
*   **Connection:** USB (Pi Host to Norns Device) OR Shared WiFi.
*   **Norns USB IP:** `192.168.51.1`
*   **Norns OSC Port:** `10111`
*   **Norns MIDI Learn UI:** `PARAMS > MAP`

---

## [CONCEPT] Generic OSC vs. `joyosc`
*   **Generic OSC:** A network protocol (format for data packets). Requires writing code (Python, Lua, C++) to define custom address patterns (e.g., `/play/kick 100`) and send via UDP. Infinite flexibility.
*   **`joyosc`:** A compiled C++ application that *uses* the Generic OSC protocol. It exclusively reads Linux `evdev` hardware events from USB gamepads and translates them into hardcoded OSC paths (e.g., `/joy/button/0 1.0`). Zero code required to run, but zero flexibility without modifying C++ source.

---

## [CONSTRAINT] The Norns MIDI Learn Limitation
**Critical Architectural Rule:** The Norns `PARAMS > MAP` (MIDI Learn) UI is hardcoded at the C++ level to *only* listen to physical hardware MIDI signals arriving at the USB or DIN ports. 

It **will ignore** MIDI messages generated virtually inside Lua scripts. Therefore, standard OSC-to-MIDI Lua translation inside Norns **cannot** trigger the `PARAMS > MAP` menu.

To achieve native `PARAMS > MAP` functionality, the Norns must perceive the Pi as a physical USB MIDI plug-and-play device. 

---

## [SOLUTION PATHS]

### Path A: Lua Parameter Mapping (Recommended, Low Complexity)
Bypasses the `PARAMS > MAP` UI. Maps incoming `joyosc` network data directly to script parameters via Lua code. 

**1. Pi Execution:**
```bash
./joyosc -h 192.168.51.1 -p 10111
```

**2. Norns Implementation (Maiden Web Editor -> `dust/code/script.lua`):**
```lua
-- Initialize virtual MIDI (invisible to PARAMS>MAP, usable by script engine)
midi_out = midi.connect(1)

function osc.init()
  -- Map joystick axis (-1.0 to 1.0) to Parameter directly
  osc.add("/joy/axis/0", function(args)
    local raw_val = args[1]
    -- Normalize to 0.0-1.0 range for Norns params
    local normalized_val = (raw_val + 1) / 2 
    -- Assumes 'cutoff' param exists in the running script
    params:set("cutoff", normalized_val) 
  end)
end
```
*Pros:* No OS modifications, highly stable. *Cons:* Requires adding 3 lines of Lua per parameter per script.

---

### Path B: USB Composite Gadget (High Complexity, True MIDI Learn)
Makes the Raspberry Pi appear to the Norns as *both* a USB Network Adapter (for SSH/OSC routing if needed) AND a physical USB MIDI Device. This allows native usage of `PARAMS > MAP`.

**1. Pi System Configuration (`/boot/config.txt`):**
Append `dtoverlay=dwc2` to enable USB peripheral mode. Add `dwc2` to `/etc/modules`.

**2. Pi USB Gadget Initialization (Root Bash Script):**
Configures the Linux kernel to present a composite USB device.
```bash
cd /sys/kernel/config/usb_gadget
mkdir -p g_norns && cd g_norns

echo 0x1d6b > idVendor  # Linux Foundation
echo 0x0104 > idProduct # Multifunction Composite Gadget
mkdir -p configs/c.1/strings/0x409

# Maintain network capability (192.168.51.1)
mkdir -p functions/rndis.usb0
ln -s functions/rndis.usb0 configs/c.1/

# Create physical MIDI endpoint
mkdir -p functions/midi.usb0
ln -s functions/midi.usb0 configs/c.1/

# Bind to USB hardware
ls /sys/class/udc > UDC
```

**3. Pi Gamepad to MIDI Routing:**
Abandon `joyosc`. Use a userspace tool (e.g., `python3-mido`, `amidi`) to read `/dev/input/js0` and write standard MIDI byte arrays directly to the virtual MIDI endpoint (typically `/dev/snd/midiC1D0`).

**4. Norns Execution:**
Plug Pi into Norns USB. Norns UI will display `"USB MIDI Device connected"`. User can now select `PARAMS > MAP` and press gamepad buttons to map them natively.

---

## [DIAGNOSTICS] Troubleshooting Matrix
| Symptom | Likely Cause | Resolution |
| :--- | :--- | :--- |
| `joyosc` outputs but Norns shows nothing | Network routing failure | Ping `192.168.51.1` from Pi. Verify cable/connection type. |
| Norns receives OSC but parameter doesn't move | Lua parameter ID mismatch | Verify exact parameter string name in script source (e.g., `params:get("volume")` vs `params:set("volume", x)`). |
| `PARAMS > MAP` ignores gamepad presses | Using Path A (Virtual MIDI) | Migrate to Path B (USB Gadget) or accept Path A limitations. |
| `joyosc` throws "permission denied" on `/dev/input/js0` | Patchbox OS user not in `input` group | Run `sudo usermod -a -G input $USER` on Pi, reboot. |
```