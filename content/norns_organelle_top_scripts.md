---
type: note
tags:
  - music-gear
  - note
created: 2026-04-30
---

# Norns & Organelle — Top 20 Scripts / Patches Each

A curated list of the most talked-about, well-documented, and widely-used scripts and patches for the monome **norns** and the Critter & Guitari **Organelle**. Sources: norns.community, awesome-monome-norns compendium, Critter & Guitari forum, Patchstorage, monome's official "summon" demo reel, and recurring forum recommendations.

---

## Norns — Top 20

Roughly grouped by purpose. Anything marked "default" ships with the OS.

### Live sampling / loopers / delays

1. **mlr / mlre** — Brian Crabtree's grid-based live sample cutter, the script that defined norns. *mlre* is the extended performance fork most people use now.

2. **cheat codes 2** (dan_derks) — Sample playground inspired by Octatrack workflows. Has a deeply documented PDF manual.

3. **otis** (justmat) — Dual tape delay / looper / sampler. Bread-and-butter for ambient and texture work.

4. **oooooo** (schollz) — Six digital tape loops. Gorgeous and immediate. Often paired with synths or pedals.

5. **reels** (its_your_bedtime) — 4-track asynchronous looper, very tape-deck feeling.

6. **compass** (Olivier) — Asynchronous looper with a command sequencer. Performance-oriented.

### Effects / processors

7. **pedalboard** (21echoes) — Chainable effects (delay, reverb, chorus, etc.). The easy way to use norns as an FX box.

8. **timeparty** (crim) — Sequenced multi-effect with parameter sequencing per slot.

9. **pools** (justmat) — Shimmer reverb. Drop-and-drone.

### Synths / drones

10. **molly_the_poly** (Mark Wheeler) — Juno-6 + Jupiter-8 + CS-80 vibes. Default install. Many tutorials.

11. **passersby** (Mark Wheeler) — West Coast-style with wavefolding, FM, LPG. Default.

12. **fm7** — DX7-inspired polyphonic FM.

13. **dronecaster** (tyleretters) — Multi-mode drone explorer.

### Samplers / sample players

14. **timber** (Mark Wheeler) — Two scripts: *keys* (single sample across keys) and *player* (whole folder). The default sampler everyone reaches for.

15. **glut** (artfwo) — Granular sampler inspired by mlr/Cumulus.

### Sequencers

16. **awake** (tehn) — Default script, two looped sequences. The "hello world" of norns sequencers.

17. **takt** (its_your_bedtime) — Digitakt-style parameter-locking step sequencer.

18. **less_concepts** (dan_derks) — Cellular-automata sequencer with a lovely interface.

19. **arcologies** (tyleretters) — A whole 2D world to build sound systems in. Has its own dedicated documentation site.

20. **orca** (its_your_bedtime port) — Devine Lu Linvega's esoteric sequencing language, on norns. Trippy and powerful.

### Strong honorable mentions

Worth installing in the same pass:

- **cyrene** — Mutable Grids drum sequencer
- **changes** / **cccccccc** — LFO-as-MIDI-CC modulators (directly useful for FX Wizard)
- **euclidigons** — Plucky geometric rhythm generator
- **monitor** — MIDI router/monitor
- **buoys** — Kinetic sequencer with MIDI CC LFO mode
- **gridstep** — 16-track polyphonic step sequencer with micro-timing
- **strides** — Sample/MIDI pattern sequencer
- **wrms** — Looper with grid integration
- **animator** — 2D polyphonic sequencer
- **quence** — Probabilistic 4-track sequencer

---

## Organelle — Top 20

The Organelle scene revolves around [patchstorage.com](https://patchstorage.com/platform/organelle/) and the Critter & Guitari forum. These patches show up in nearly every "what should I download first" thread.

### Frameworks / environments (start here)

1. **Orac** (thetechnobear) — Not a patch, an environment. Modular host that turns the Organelle into a chainable rack of synths/FX/sequencers. By far the most recommended single thing to install.

2. **Mother Patches / Mi modules** (thetechnobear) — Mutable Instruments ports (Plaits, Rings, Clouds, Elements, Braids) running natively on Organelle, also usable as Orac modules.

### Stock Critter & Guitari favorites

3. **Basic Poly** — The reference polyphonic synth; foundation many newcomers learn first.

4. **Polybeats** — Cyclical step drum sequencer with a unique workflow. Famously divisive then beloved.

5. **Mother Synth** — Subtractive C&G stock synth.

6. **Nori Grains / Nori Sampler** — C&G granular and sampler patches. Hugely popular.

7. **C&G Rhodes** — Simple Rhodes emulation. The "stock test sound" for many users.

8. **Drone 1** — Harmonic drone.

9. **Steppy Delay** — C&G stepped delay/echo.

10. **Arpeggio Synth** — Built-in arp. Great for driving external gear over MIDI.

### Community heavyweights

11. **Samplenest** (WyrdAl) — The sampler patch most people on the forum point to.

12. **Juno-104** (Rawticks) — Juno-style poly synth, frequently cited.

13. **Roganelle + Tremolonelle** (fuurther) — Simple, musical synth/effect pair.

14. **Continental Breakfast Organ** — Beloved organ patch.

15. **CA Filter** (chrisk) — Cellular automata filter. Cited as some users' all-time favorite.

16. **Cassette LinnDrum LM-2** (Henrik) — Sampled LinnDrum with cassette character.

17. **ComputerRhythm78** — Drum machine. "Instant Beach House."

18. **CLDS** — Mutable Clouds-style granular processor. Classic FX patch.

19. **Ambient Guitar** — Reverb/loop combo aimed at processing guitar input.

20. **Euclidean Rhythms / Euclidean Traveler** (shreeswifty) — Polyrhythmic sequencers, both as MIDI generators and synth voices.

### Strong honorable mentions

- **CZZ** — Synth patch
- **Aquarius 4** — Synth
- **DX7** — FM synth port
- **Faust** — DSP-based patches
- **Septavox port** — C&G Septavox emulation
- **MuChord** — Chord/arp generator
- **Zone** — Effect patch
- **J Dillicious** — Drum patch
- **Dust** (Kyle Werle) — Experimental textures
- **YUE** — Synth/sequencer
- **Fruit Machine** — Multi-FX patch of patches
- **Icarus port** — Port of the infinitedigits norns script
- **PolyParrot** — Polyphonic synth
- **Pocket Batería** — Multisample Euclidean drum sequencer
- **Fugue Buddy** — Echoing transposition tool

---

## How this connects to controlling your Kastle FX Wizard

Three categories matter most for the FX Wizard MIDI workflow:

### Sound sources to feed into it

- **Norns:** molly_the_poly, fm7, passersby, takt
- **Organelle:** Basic Poly, Mother Synth, Juno-104, any of the Mi modules

### Live samplers / loopers whose output you'll mangle

- **Norns:** mlr, oooooo, otis, cheat codes
- **Organelle:** Samplenest, Nori, Orac chains

### MIDI sequencers / modulators to control its CCs

- **Norns:** orca, cccccccc, changes, monitor, awake (with MIDI out)
- **Organelle:** Orac sequencer modules, Arpeggio Synth, Polybeats, Euclidean Rhythms

---

## Practical advice

Install **five from each list**, not twenty. Pick one looper, one synth, one sequencer, one effect, and one weird thing per device. Live with that combo for a couple of weeks, then rotate.

The "I have 200 patches and can't decide" problem is solved by constraint, not by more patches.

---

## Useful links

- **norns.community** — https://norns.community/
- **monome docs** — https://monome.org/docs/norns/
- **lines forum** — https://llllllll.co/
- **awesome-monome-norns** — https://github.com/p3r7/awesome-monome-norns
- **Patchstorage (Organelle)** — https://patchstorage.com/platform/organelle/
- **Critter & Guitari forum** — https://forum.critterandguitari.com/
- **C&G official patches** — https://www.critterandguitari.com/organelle-patches
