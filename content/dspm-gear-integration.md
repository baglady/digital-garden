---
type: note
tags:
  - music-gear
  - note
  - research
created: 2026-06-19
---

# DSPM rig integration — norns + Octatrack + Organelle M + crowd phones

How to wire the **Octatrack MkII**, **Organelle M**, and a **CME USB‑MIDI host box** into the
existing `dspm-archive` system (norns running `dspm_archive.lua` + the Node **bridge** that
aggregates many phones → one OSC stream to norns).

Companion research already in this vault:
- [[norns_organelle_top_scripts]] — what to actually run on each device (Orac on Organelle, etc.)
- [[pijoyosc2norns]] — **the key norns MIDI constraint** (see "Constraint" below)

---

## The three domains (keep them separate in your head)

The rig has three independent signal layers. Don't conflate them — each piece of gear sits on a
different combination of them.

| Domain | Carries | Who's on it today | What we're adding |
| :-- | :-- | :-- | :-- |
| **Network / OSC** | phone touches, webhooks | phones → bridge → norns `:10111` | bridge also emits **MIDI** |
| **MIDI** | clock, notes, CC | (none yet) | OT ↔ norns ↔ Organelle, + bridge→gear CC |
| **Audio** | the actual sound | norns out | OT/Organelle → norns in, OT as mixer |

Your stated goals touch all three:
1. **Crowd controls OT + Organelle** → *network → MIDI* (bridge translates phone XY/webhooks to MIDI CC).
2. **They feed audio into norns** → *audio* (OT/Organelle outs → norns in; norns samples/mangles them).
3. **They sequence norns** → *MIDI* (OT/Organelle send notes + clock → norns).

---

## The critical constraint (from [[pijoyosc2norns]])

norns' `PARAMS > MAP` (MIDI‑learn) UI **only listens to physical hardware MIDI ports**. It ignores
MIDI generated virtually inside Lua. Consequences for us:

- **norns receiving notes/clock from a real cable (OT via its USB host port) → works, fully mappable.** ✅
- **norns sending MIDI out via `midi.connect()` → works fine** (the constraint is input‑only). ✅
- So **the crowd must reach OT/Organelle through the bridge's own MIDI output, NOT through norns.**
  We do NOT try to make norns relay phone data out as MIDI and MIDI‑map it — that path is the one
  the constraint blocks. The bridge (laptop) sends MIDI directly. This keeps norns' audio thread
  untouched, exactly like the OSC design ([[bridge-design]] principle: norns sees one peer).

---

## Hardware topology (USB‑MIDI host box)

Port realities to design around:
- **Octatrack MkII** — 5‑pin **DIN** MIDI In/Out/Thru only. No USB MIDI.
- **Organelle M** — its USB‑A port is a **host** port (for WiFi dongles / class‑compliant USB‑MIDI
  controllers). So to *send* MIDI to the Organelle you plug a class‑compliant USB‑MIDI device (or the
  host box's output) **into** the Organelle, or run **network MIDI** to it over WiFi. ⚠️ *Verify on
  your unit which it expects — this is the one hardware detail that decides the cabling.*
- **norns (shield XL)** — USB **host** ports; talks USB‑MIDI to class‑compliant devices, and DIN via
  a USB‑DIN adapter.
- **Laptop (the bridge)** — USB; can be the MIDI hub directly, OR drive the CME host box.
- **CME USB‑MIDI host box** — glues USB‑MIDI **device**-class gear together (and to DIN, depending on
  model) **without needing a computer**. It's the piece that lets the DIN‑only Octatrack and the
  USB Organelle share a MIDI bus, and is your no‑laptop fallback.

### Recommended bus (laptop present — the show rig)

```
                         ┌─────────── MIDI clock + notes ───────────┐
                         │                                          │
  phones ─ws→ BRIDGE ─OSC→ norns :10111        OCTATRACK (DIN) ──────┼─→ Organelle M
   (laptop)    │  └─MIDI CC──────────────────────→ (host box / DIN bus)
               │                                          │
               └── USB → CME host box ── DIN → Octatrack In
                                      └─ USB → Organelle host port

  AUDIO:  Organelle out ─┐
          Octatrack out ─┼─→ norns IN  (norns samples/mangles)
          norns out ─────┴─→ Octatrack IN (OT as sampler/mixer)  ← optional loop
```

- The **laptop/bridge** is the MIDI hub *and* the clock-injection point for the crowd layer.
- The **CME host box** is what makes OT (DIN) and Organelle (USB) one bus. With no laptop, the host
  box alone keeps OT↔Organelle↔norns talking (clock + notes) — the rig still plays, just without the
  crowd/CC layer. Good resilience story, mirrors the project's "remote path is purely additive" ethos.

---

## Clock master — the open decision

You haven't picked one. Trade-offs:

| Master | Pros | Cons |
| :-- | :-- | :-- |
| **Octatrack** *(recommended)* | Best sequencer + it's already your audio mixer/sampler hub; rock-solid clock; sequences norns + Organelle natively | Crowd can't change *tempo* (only params) unless bridge can nudge OT |
| **norns** | Lua clock can be modulated; Link-capable | Weaker as a hardware sequencer; OT prefers to lead |
| **Bridge / Ableton Link** | **Phones could change tempo**; web-native | Most moving parts; OT's Link support is limited (DIN clock only) |

**Recommendation:** **Octatrack = master clock + sequencer + audio hub.** Set norns `PARAMS > CLOCK
> source = midi` (slaves to OT). Organelle slaves to OT clock too. The **bridge stays a
param-modulation layer** (CC, not tempo) — simplest, and matches how the crowd already works (they
bend parameters, they don't run transport). If you later want **crowd-driven tempo**, switch to
Link/bridge-clock; note OT only follows DIN MIDI clock, so the bridge would send MIDI clock out the
CME box to OT.

---

## Goal 1 — Crowd controls OT + Organelle (bridge → MIDI CC)

Extend the bridge so each aggregated tick *also* emits MIDI CC, in parallel with the existing OSC to
norns. Architecture is unchanged: phones → bridge aggregation → **one** low-rate output, now fanned
to both norns (OSC) and OT/Organelle (MIDI). This is the same "norns sees one peer" guarantee
([[bridge-design]]) applied to MIDI: OT/Organelle each see one steady CC stream regardless of crowd
size.

Implementation sketch (Node, in `bridge/bridge-server.js`):
- Add a MIDI lib: `easymidi` or `jzz` (`npm i easymidi`).
- Open the CME host box's output port at startup (alongside the existing `osc.open()`).
- In `addChannel()` / `CHANNELS`, allow a channel to carry an optional `{ cc, midiCh }` mapping.
- In the tick loop (where it already does `osc.send(...)` per continuous channel), if the channel has
  a CC mapping, also `output.send('cc', { controller: cc, value: Math.round(v*127), channel: midiCh })`.
- Webhooks (`POST /hook/<path>`) then drive OT/Organelle CCs for free — Twitch/Stripe → CC.
- The admin **kill-switch / crowd dimmer** already gates forwarding; route MIDI through the same gate
  so the performer mute also mutes crowd→gear.

Target mappings:
- **Organelle** — running **Orac** ([[norns_organelle_top_scripts]]): Orac modules take MIDI CC for
  their params; map phone XY → filter/FX-depth CCs. Easiest expressive win.
- **Octatrack** — MIDI CC controls scenes/crossfader/track params; map a phone axis to the
  **crossfader** for crowd-driven scene morgraphs, or to FX1/FX2 amount per track.

Keep one new doc/section as the **CC map** (channel → CC#), the MIDI analogue of
[[control-surface-mapping]].

---

## Goal 2 — They feed audio into norns

- **Organelle out** and/or **Octatrack out** → **norns audio IN**. `dspm_archive.lua` is a
  `barcode`-derived live sampler/looper, so it will record/mangle whatever you feed it — point a
  voice's input at the live input and the crowd is now mangling the Organelle/OT in real time.
- Inverse loop (optional): **norns out → Octatrack IN**, using OT as the sampler/mixer/FX so the OT
  captures norns (and the crowd's effect on it) into its own banks. OT becomes the front-of-house
  mixer for the whole rig.
- Watch gain staging and ground-loop hum when everything shares the audio bus; the manifest's
  `offsets_sec` (session bundle) is where you'd align an OT/field recording against norns' logs later.

---

## Goal 3 — They sequence norns (OT/Organelle → notes → norns)

- OT MIDI Out (or Organelle) → **norns USB host port** (via CME box / USB‑DIN adapter). Because this
  is a *physical* port, norns sees it natively — fully usable by the script **and** `PARAMS > MAP`
  (the constraint only blocks *virtual* Lua MIDI, not this). ✅
- `dspm_archive.lua` is barcode (sample-looper), not a synth voice — to be "sequenced" it needs a
  `midi.connect()` + `event` handler that maps incoming notes to actions (trigger record, jump loop
  points, switch buffers, retrigger voices). Small addition; mirrors the existing `osc.event` tiering
  in [[control-surface-mapping]]. Alternatively run a *synth* script (molly_the_poly / fm7 from
  [[norns_organelle_top_scripts]]) on norns when you want OT to play norns as an instrument.
- OT also clocks norns here (Goal: clock master = OT). One cable does double duty (notes + clock).

---

## Suggested build order

1. **MIDI clock + notes only** (no crowd): OT master → CME box → norns + Organelle. Confirm tempo
   sync and that OT can trigger norns. Pure hardware, no code. *(Resilience baseline — works with no
   laptop.)*
2. **Audio in**: patch Organelle/OT outs into norns in; verify the crowd already mangles them via the
   existing phone path.
3. **Bridge → MIDI CC**: add `easymidi` to the bridge, expose a CC map, route phone XY + webhooks to
   Organelle(Orac)/OT CCs. Gate through the existing kill-switch.
4. **norns note handler**: add `midi.connect()`/`event` to `dspm_archive.lua` so OT patterns drive
   record/loop/buffer actions.
5. *(Optional later)* crowd-driven **tempo** via bridge MIDI clock → OT.

---

## Routing patterns from the off-grid research ([[research off grid av]])

That doc's "Networking Matrix" already solved most of the MIDI-glue problem for this exact gear set.
Key reusable patterns:

### A. Pi (Patchbox OS) as the OSC↔MIDI translator — *the strongest option*
Instead of (or alongside) the Node bridge emitting MIDI, run a **Raspberry Pi on Patchbox OS** as a
dedicated OSC→MIDI bridge. This maps **directly onto the project's existing "Pi behind the Opal,
always-on" deploy profile** (see repo `deploy/README.md`) — that Pi already exists in the plan, so
giving it the MIDI job is nearly free.
- **Pure Data route:** `mrpeach/osc` → `[unpackOSC]` → `[ctlout]`/`[noteout]`, launched headless at
  boot via Patchbox. Phones → bridge OSC → Pi → MIDI CC/notes out to OT (DIN) + Organelle (USB).
- **Python route (easier to hack):** `python-osc` + `mido` — a ~20-line router, same idea, easier to
  add custom mapping logic than Pd.
- The Pi can be the **USB host** that the CME box plugs into, making OT(DIN)+Organelle(USB)+norns(USB)
  one bus *without a laptop present* — the resilient, gig-ready config.

This is cleaner than putting MIDI in `bridge-server.js` if the Pi is already in the rig: keep the Node
bridge doing phones↔OSC↔norns (its proven job, [[bridge-design]]), and let the Pi own OSC↔MIDI.
*Decision: Node-bridge-emits-MIDI (one box, laptop shows) vs Pi-translator (always-on, no laptop).
Pick per gig; the CC map is identical either way.*

### B. Reaching the Organelle M — resolved
Three working paths (earlier I flagged this as the one unknown):
1. **USB into Organelle's host port** via the CME box / a class-compliant USB-MIDI device.
2. **Network MIDI (RTPMIDI)** over WiFi — Organelle **M has WiFi** (the older Organelle didn't, which
   is why the off-grid doc routed through the Pi). RTPMIDI on Patchbox ↔ Organelle over the venue LAN
   means **no cable to the Organelle at all** — fits the wireless ethos of the phone rig.
3. Pi as USB host forwarding to it (pattern A).

### C. Orac as the cross-device fabric ([[norns_organelle_top_scripts]])
Running **Orac on both norns and Organelle** links them over Orac's own MIDI networking — LFOs/seqs
route between the two boxes as if one instrument. This is a high-leverage way to hit **Goal 3
(sequence norns)** and share modulation, on top of the raw note/clock wiring.

### D. Audio-to-CV / pitch-tracking (future)
The off-grid doc's `[sigmund~]`/`[env~]` Pd patches on the Pi can turn norns/OT audio into CV or MIDI
— relevant if a modular or Crow ([[research off grid av]] §7B) ever joins. Not needed for the core
three goals, but the Pi-in-the-rig makes it a small add later.

### E. Multitrack capture
Patchbox's Non-Mixer/Ardour-headless can record norns (USB Audio 1) + Organelle (USB Audio 2) on
**separate tracks**, triggered by OSC — a richer version of the session-bundle audio layer the repo
already aligns via `offsets_sec`.

---

## Open hardware checks (verify before buying cables)
- Exact **CME model** (host-only vs host+DIN) — decides whether OT's DIN lands on the box directly or
  needs a USB‑DIN adapter.
- How **Organelle M** wants its MIDI (host port w/ class‑compliant device, vs network MIDI over WiFi).
- Whether the laptop drives the CME box as a USB device, or the box runs standalone (no‑laptop set).
