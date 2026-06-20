---
type: note
tags:
  - music-gear
  - note
created: 2026-06-20
---

# pure_data_patch_collection

_Converted from `pure_data_patch_collection.pdf`_

Pure Data Patch Collection — Reference Guide
Page 1
Pure Data Patch Collection — Reference Guide
A comprehensive reference for a personal collection of Pure Data (Pd) patches, instruments,
environments, and utilities. Patches are grouped by function/category with notes on origins,
dependencies, and notable characteristics.
Table of Contents
1.  [Major Environments & Frameworks](#major-environments--frameworks)
2.  [Synthesizers & Oscillators](#synthesizers--oscillators)
3.  [Granular & Sampling](#granular--sampling)
4.  [Sequencers & Rhythm](#sequencers--rhythm)
5.  [Effects & Processing](#effects--processing)
6.  [Generative & Algorithmic](#generative--algorithmic)
7.  [Noise & Drone](#noise--drone)
8.  [Educational & Reference](#educational--reference)
9.  [Visual & Data](#visual--data)
10.  [MIDI & Controllers](#midi--controllers)
11.  [Loops & Live Performance](#loops--live-performance)
12.  [Single-Patch Compositions & Artworks](#single-patch-compositions--artworks)
13.  [Utilities & Tools](#utilities--tools)
Major Environments & Frameworks
Automatonism+3.1
Type: Full modular synthesis environment
Author: Johan Eriksson
License: GNU GPL v3
One of the most complete and well-known Pure Data projects. Automatonism is a virtual modular synthesizer built
entirely in vanilla Pd, modeled on the signal flow of the Eurorack hardware format. Version 3.1 (the copy in this
collection) expanded the module library to 81 modules, including oscillators, filters, envelopes, effects, sequencers,
LFOs, and a preset management system.
Key features:
  No prior Pd knowledge required — works as a standalone instrument


Pure Data Patch Collection — Reference Guide
Page 2
  Integrated Quick Guide and Manual as navigable Pd patches
  Dynamic preset management with parameter mapping
  ALGOMATRIX , CHORD-SYNTH , PERCUSSIO , and other advanced modules added in v3
  Runs on Windows, macOS, Linux, and ARM devices (e.g., Raspberry Pi)
  Built with vanilla Pd — can be adapted for MobMuPlat (iOS/Android)
  Eurorack-compatible signal conventions (CV as ±1 audio signals)
Usage: Open main.pd , read the integrated manual, patch modules together with patch cables. No external
libraries required.
WebPd-main
Type: Pure Data web compiler / runtime
Author: Sébastien Piquemal (sebpiq)
License: LGPL
Repo: https://github.com/sebpiq/WebPd
WebPd compiles Pure Data patches into high-performance, human-readable JavaScript or AssemblyScript that runs
natively in a browser without plugins. It is not a live Pd interpreter but a lean audio compiler — it converts the Pd
audio graph and DSP objects into standalone web audio code.
Key features:
  Online compiler at sebpiq.github.io/WebPd_website — upload a patch, get a runnable web page
  CLI available via npm (requires Node.js 18+)
  Generates integrable code that pairs well with Three.js, p5.js, HTML/CSS UIs
  Sponsored by the DAFNE+ EU Horizon Europe research project and IRCAM/WAM team
  Alpha state — not all Pd objects are supported; check the roadmap on GitHub
Usage notes:
  Always use [trigger] to make message order explicit
  Use [samplerate~] rather than hardcoded values
  GEM and the Pd GUI are out of scope — audio DSP only
Automatonism (see also Automatonism+3.1 above)
Earlier versions of Automatonism (1.x, 2.x) circulated widely. Version 2.0 featured 67 modules; 3.x expanded to 81. If
both versions are in the collection, note that the save path ( AUTOMATONISM-1.1/ or similar) must match the
directory name.
pure_modules
Type: Modular abstraction library


Pure Data Patch Collection — Reference Guide
Page 3
A collection of reusable Pd abstractions intended as building blocks for larger patches. Typically includes envelopes,
oscillators, filter wrappers, and utility objects. Functions as an internal "library" rather than a standalone instrument.
ARGOPd-master
Type: Algorithmic/generative composition environment
A generative composition framework for Pure Data. ARGO (or similar acronym) patches often implement rule-based
or stochastic musical systems. Likely uses [random] , [sel] , and timing/metro objects to drive generative
sequences. Check internal documentation for setup instructions.
extendedview-extended_view_toolkit-v0.4_rotterdam-17-g55bb6b1_545399
99431b1
Type: GUI/visualization toolkit
An extended view toolkit providing enhanced interface elements for Pd patches. The rotterdam tag suggests a
connection to Rotterdam-area Pd workshops or development sprints. Adds GUI components beyond vanilla Pd's
basic sliders, toggles, and number boxes.
malinette_v0.89_545b76f488e9b
Type: Live performance / sequencer environment
Malinette is a Pd-based live coding and sequencing environment. Designed for live performance with a focus on
pattern-based composition. Version 0.89 is a late beta build with a relatively mature feature set.
egregore_linux_56224ffce8ac6.tar.gz
Type: Networked / multi-agent system (Linux)
Packaged as a tarball for Linux. "Egregore" suggests a networked or multi-instance generative system where multiple
Pd processes interact. May use [netsend] / [netreceive] or OSC for inter-process communication.
Jags-v1-2_59bfc42fd9892
Type: Live performance instrument
Jags is a performance-oriented Pd patch. v1.2 suggests a stable release with iterative improvements. Likely a looper
or live processing instrument based on the naming pattern.


Pure Data Patch Collection — Reference Guide
Page 4
Synthesizers & Oscillators
2oscringnoise1.pd
Type: Dual-oscillator ring modulation with noise
A single patch combining two oscillators with ring modulation and noise injection. Classic combination for metallic,
inharmonic timbres. Likely uses [osc~] , [*~] , and [noise~] as core objects.
miniwoog_1_0_5421aceb02aa0
Type: Moog-style subtractive synthesizer
A Pd emulation of the Minimoog synthesizer architecture. Features a classic signal path: oscillator(s) → ladder filter
→ amplifier envelope. Version 1.0.
Signal path (typical):
  3× VCOs ( [osc~] or wavetable)
  4-pole ladder low-pass filter approximation
  ADSR envelopes for filter and amplitude
  MIDI control via [notein] or similar
synth_51c11bba06ea8
Type: General synthesizer patch
A general-purpose synthesizer. The hex suffix indicates a pdpatchrepo.info upload. Likely a subtractive or FM synth
with basic controls.
Additive_FM_AMSynth_5421b05dd2dba.pd
Type: Additive + FM + AM synthesis hybrid
A hybrid synthesizer combining additive synthesis (multiple oscillators summed), frequency modulation (FM), and
amplitude modulation (AM). Demonstrates synthesis crossover techniques. A good study patch.
fmdrone1
Type: FM synthesis drone
Frequency modulation synthesizer configured for sustained drone sounds. FM drones typically use feedback
operators or closely-tuned modulator/carrier ratios for slowly evolving timbre.


Pure Data Patch Collection — Reference Guide
Page 5
qtfm1
Type: Quadrature / through-zero FM
Quadrature FM patch. Through-zero FM (TZFM) allows the modulator to invert the carrier phase when it crosses zero
frequency, enabling richer, more Buchla-style FM tones. Uses audio-rate frequency modulation.
threeosc1
Type: Three-oscillator synthesizer
Simple three-oscillator additive or subtractive patch. Likely stacks [osc~] objects with detuning for
chorus/thickness.
two_ops1poly
Type: Two-operator FM synthesizer (polyphonic)
Two-operator FM synth with polyphony. Uses [poly] or similar voice management. Two operators (one carrier, one
modulator) are the simplest FM configuration — analogous to Yamaha DX "algorithm 32."
vosimish1
Type: VOSIM-inspired vocal synthesis
VOSIM (VOice SIMulation) is a synthesis technique developed by Werner Kaegi and Stan Tempelaars in the 1970s
for vowel-like sounds. Uses trains of Gaussian or squared-sine pulses. This patch approximates VOSIM behavior in
Pd.
small_paul1
Type: Simple synthesizer / educational patch
A compact synthesizer, possibly a simplified subtractive or additive design. "Small Paul" may reference Miller
Puckette's "Paul" synthesis algorithms (sideband stretching / pitch-synchronous synthesis).
fbfm1r
Type: Feedback FM synthesizer
Feedback frequency modulation — a single operator feeds back into its own frequency input. Creates increasingly
complex and noisy timbres as feedback amount increases. Core to Yamaha DX7 operator self-feedback.


Pure Data Patch Collection — Reference Guide
Page 6
Granular & Sampling
SliceJockey-3.0.0
Type: Real-time beat slicer / live performance game
Author: Katja Vetter (katjav)
Website: http://www.katjaas.nl/slicejockey/slicejockey.html
One of the most celebrated patches in the Pd community. SliceJockey records sound from a microphone in real time,
slices it into segments, and allows live performance manipulation of those slices. Originally built for Pd-Extended;
version 3.0.0 was rebuilt for vanilla Pd.
Key features:
  Real-time "acoustic slicing" from microphone input
  20-parameter XY control surface for live manipulation
  Runs on Linux (Intel + ARM), macOS, and Windows (via Wine)
  Uses custom externals [slicerec~] and [sliceplay~] (available via Deken)
  Built-in comprehensive help system (click ? on the front panel)
  Originally released 2011; v3 released ~2019
Dependencies: A few externals from Deken (documented on the project webpage). Silence-threshold setting
important for noisy mic setups.
grain_delay3
Type: Granular delay effect
A granular processor in delay configuration. Incoming audio is captured and re-read in small grains with variable
playback position, creating pitch-shifted and time-smeared effects.
grainsamplerfx1
Type: Granular sampler with effects
Combines granular playback of a loaded sample with integrated effects processing. Useful for textural sample
transformation.
grainstates1r
Type: Granular synthesis with state management
Granular synthesizer with preset/state recall functionality. The r suffix likely indicates a revised or release version.
grainstates1r (1)


Pure Data Patch Collection — Reference Guide
Page 7
Duplicate or variant of grainstates1r . Compare the two to identify differences.
grainstates2
Type: Granular synthesis (version 2)
Follow-up to grainstates1r with likely expanded parameters or improved grain management.
grainsamplerfx1
See listing above.
Sequencers & Rhythm
beatmangle_51e49405225a4.pd
Type: Beat mangler / rhythmic processor
A rhythm-focused patch that manipulates beat patterns through cutting, rearranging, or time-stretching segments.
"Mangling" implies aggressive rhythmic transformation.
groovebox1r4
Type: Groovebox — drum machine + bassline
A self-contained groovebox combining a step sequencer for drums and a melodic bassline sequencer, inspired by
hardware grooveboxes like the Roland MC-303. Revision 4 suggests a mature, feature-complete build.
groovebox2
Type: Groovebox (version 2)
Second-generation groovebox patch with likely improvements to UI, voices, or sequencer length.
nanopadseq1
Type: NanoPAD-driven sequencer
A step sequencer designed for use with the Korg NanoPAD MIDI controller. Maps pad hits to sequence steps for
tactile pattern programming.


Pure Data Patch Collection — Reference Guide
Page 8
seq453
Type: Step sequencer (4 or 5 steps × 3 channels?)
A step sequencer — the numbering may indicate voice count or step count. Likely vanilla Pd using [metro] and
[counter] for timing.
ppsq1
Type: Pattern/phrase sequencer
A phrase-based sequencer allowing pattern chaining or phrase composition beyond simple step sequences.
midistep1
Type: MIDI step sequencer
A step sequencer with MIDI output. Sends note on/off messages to external MIDI devices or virtual instruments.
sequenzquadrat20a
Type: Grid sequencer
"Sequenzquadrat" (German: sequence square) — a grid/matrix sequencer. The 2D grid interface maps rows to
pitches and columns to time steps.
sequenzquadrat3r
Type: Grid sequencer (version 3, revised)
Third iteration of the Sequenzquadrat, with revisions.
randomperc1
Type: Random percussion generator
Generates percussion patterns stochastically. Uses [random] to select drum sounds/parameters at each step,
creating evolving rhythmic patterns.
randomsub2r
Type: Random subtractive synthesizer
Random parameter generation applied to a subtractive synth — pitches, filter cutoffs, or envelopes are randomized
each trigger.


Pure Data Patch Collection — Reference Guide
Page 9
wii_grid_add_blips1
Type: Wii controller + grid sequencer
Uses a Nintendo Wii remote (via OSC or HID) as input to a grid-based blip sequencer. The accelerometer data likely
modulates pitch or timing.
wii_plink
Type: Wii remote instrument
A plinking/pitched instrument controlled by Wii remote gestures. Motion data mapped to note triggers or pitch.
wolframdrums1
Type: Wolfram / cellular automata drum sequencer
Uses Wolfram elementary cellular automaton rules to generate drum patterns. Automaton states evolve over time,
producing deterministic but complex rhythmic results. Rule 30, 110, etc. produce dramatically different patterns.
Effects & Processing
chorus_sdd_320_552ec68e4ad54
Type: Chorus effect — SDD-320 emulation
An emulation of the AMS/Eventide SDD-320 Digital Delay — a classic studio chorus/doubling unit used extensively
on records from the 1980s. Implements the characteristic short-delay chorus with LFO modulation.
chopsuey_51c1df58224fd.pd
Type: Audio chopper / glitch processor
"Chop suey" — a patch that rapidly gates, chops, or slices incoming audio into fragments. Creates stutter and glitch
textures.
steadystateblur1
Type: Spectral blur / smear effect
A "steady state" processor that blurs audio over time — likely using FFT or delay-based techniques to smear
transients and create a continuous, blurred version of the input.


Pure Data Patch Collection — Reference Guide
Page 10
feedbackroom1
Type: Feedback reverb / room simulation
A feedback-based room simulation. Uses delay networks with controlled feedback levels to simulate acoustic space.
Related to feedback delay network (FDN) reverb topology.
2polefbloop1b
Type: 2-pole feedback filter loop
A two-pole resonant filter in a feedback configuration. Self-oscillating at high resonance values; a classic building
block for filter-based synthesis and feedback drones.
DIY2_52dc88fc0ef37
Type: DIY/custom effects patch
A personal effects chain or utility patch. The "DIY" label suggests a handbuilt, custom-purpose patch rather than a
polished instrument.
rg.ambi~_54ef8c0162185
Type: Ambisonic spatialization
An ambisonics-based spatialization patch. ambi~ objects handle encoding/decoding of multichannel spatial audio in
B-format or higher-order ambisonics. Useful for spatial audio composition and 360° sound design.
sixtracking1
Type: 6-channel tracking / mixer
A six-channel mixing or spatial tracking patch. May implement a 6-track mixer or track up to 6 simultaneous
voices/sources in space.
vmix1
Type: Virtual mixer
A virtual mixing desk in Pd. Routes and balances multiple audio sources with level, pan, and possibly EQ controls.


Pure Data Patch Collection — Reference Guide
Page 11
Generative & Algorithmic
algorithmicacid_51aa240ebf8a7
Type: Algorithmic acid bassline generator
Generates acid bassline patterns algorithmically — sequences of pitches, accents, and slides reminiscent of the
Roland TB-303 but driven by algorithmic rules rather than manual programming.
generative_collection
Type: Collection of generative patches
A folder containing multiple generative composition patches. Likely includes Markov chains, L-systems, probabilistic
sequencers, and/or self-modifying patches.
mnbgenerativeradio_51b65128ad025
Type: Generative radio / streaming composition
A generative "radio" patch — produces a continuously evolving stream of music/sound without real-time human input.
The "radio" metaphor implies an always-on, self-running broadcast.
chaosmonster1
Type: Chaos synthesis / chaos theory oscillator
Uses chaotic dynamical systems (Lorenz attractor, logistic map, or Chua's circuit simulation) to generate
unpredictable but bounded audio signals. Classic chaotic synthesis technique.
chaosmonsters02-04
Type: Chaos synthesis (variants 2–4)
A series of chaos oscillator patches. Different variants likely use different attractor equations or map them to audio in
distinct ways.
chaosmonsters05_06
Type: Chaos synthesis (variants 5–6)
Further chaos synthesis variants. As the series progresses, typically more complex attractors or higher-dimensional
chaos systems are implemented.


Pure Data Patch Collection — Reference Guide
Page 12
procesovzero5_54467e87eb587
Type: Generative process / algorithmic composition
"Proceso cero" (Spanish: zero process) — suggests a generative compositional process starting from a null state and
evolving. Likely algorithmic with probabilistic or rule-based evolution.
PerotinusRandom.pd_51ae6a7c3143f
Type: Medieval polyphony + randomization
Named after Pérotin (c. 1160–1230), the Notre Dame school composer known for organum and early polyphony.
This patch likely generates randomized medieval-style polyphony, applying stochastic processes to archaic harmonic
rules.
PerotinusRandom.pd_51ae6a7c3143f (1)
Duplicate or variant — compare for differences in the random algorithm or voice count.
mnb_instruments_wip
Type: Work-in-progress instrument collection
A development folder of instruments from the "MNB" collection (same author as mnbgenerativeradio ). WIP
status — patches may be incomplete or experimental.
newscoolish1r11
Type: Generative / experimental patch (revision 11)
Eleven revisions suggest an actively developed experimental patch. The name implies exploration of "coolish" tonal
or textural ideas. The heavy iteration history is noteworthy.
Song_0000_51aa0cfcc8982
Type: Composed generative piece
A numbered composition — "Song 0000" suggests it is the first in a potential series. A self-contained generative or
composed Pd patch rather than a reusable instrument.
Composition4_52005b7d65c7d.pd
Type: Composed piece (no. 4)
The fourth in a composition series. A self-contained Pd composition using the patch itself as the score and performer.


Pure Data Patch Collection — Reference Guide
Page 13
readymade3a1r
Type: Readymade / found-sound composition
Named after Duchamp's readymade concept — a patch that uses found or pre-existing audio material as
compositional substance. The 3a1r suffix indicates version 3a, revision 1.
Noise & Drone
historynoise1
Type: History-based noise generator
A noise generator that uses historical input (audio feedback history, buffer states) to shape its output. Each iteration is
colored by previous states — a form of memory-based noise.
NuclearBlackNoisePd
Type: Extreme noise / black noise generator
Black noise has a power spectral density decreasing steeply with frequency (opposite of pink noise). "Nuclear"
intensity suggests high-amplitude, harsh noise design. An extreme noise synthesis patch.
wtnoiseloop1
Type: Wavetable noise loop
A wavetable-driven noise loop. Uses a noise-derived or noise-infused wavetable to create looping tonal-noise hybrid
sounds.
rksubnoiseloop
Type: Subtractive noise loop (RK series)
A subtractive synthesis patch with a noise source as the primary oscillator, filtered and looped. "RK" may indicate the
author's initials.
wt-ring
Type: Wavetable ring modulation
Wavetable-driven ring modulation. Two wavetables are multiplied together, producing sum-and-difference
frequencies — classic ring mod behavior with complex wavetable control.


Pure Data Patch Collection — Reference Guide
Page 14
shedding_hydrogen_51f039e72f3d5.pd
Type: Ambient / generative sound piece
A poetic title suggesting decay, transformation, and lightness. Likely a long-form generative ambient piece using slow
parameter evolution.
shore_51ab6b4c824c8
Type: Ambient / atmospheric soundscape
Evocative of ocean shoreline sounds. May use noise filtering and modulation to simulate water, wind, or
environmental textures.
Educational & Reference
The-Theory-and-Technique-of-Electronic-Music-Max-Patches-main
Type: Companion patches to Miller Puckette's textbook
Author: Miller Puckette (and community contributors)
Book: The Theory and Technique of Electronic Music (World Scientific, 2007)
Free PDF: http://msp.ucsd.edu/techniques/latest/book.pdf
Miller Puckette — creator of both Max and Pure Data — wrote this definitive textbook on electronic music DSP. All
examples in the book use Pure Data, and this repository contains the companion patches for every chapter.
Topics covered by the patches:
  Sinusoids, amplitude, and frequency (Chapter 1 — A01.sinewave.pd etc.)
  Wavetables and samplers
  Audio and MIDI I/O
  Envelope, noise, and filtering
  Modulation (AM, FM, ring mod)
  Sampling and delay
  Fourier transforms and spectral processing
  Waveshaping and distortion
Note: The repository title mentions "Max Patches" but the patches are in Pd format — likely a naming artifact.
Tutorial3Pd / Tutorial4Pd / Tutorial5Pd
Type: Tutorial patches (numbered series)


Pure Data Patch Collection — Reference Guide
Page 15
A sequence of tutorial patches for learning Pd. Numbered 3–5 suggests they are part of a larger series. Likely cover
progressively complex topics: basic synthesis (3), sequencing/MIDI (4), and effects/DSP (5).
expr_ep_519d8acd1024d
Type: [expr] / expression tutorials
A collection of patches demonstrating the [expr] object, which allows C-style mathematical expressions directly in
Pd. [expr] is essential for custom signal processing and control logic.
input_text
Type: Text input utility / tutorial
A patch or collection demonstrating text input handling in Pd. May use [symbol] , [text] , or [entry] objects
for string manipulation.
Visual & Data
DataStructurVisuals_5e8fa42739544
Type: Data structure visualization
Demonstrates Pd's data structures feature — one of Pd's lesser-known capabilities allowing custom GUI elements
driven by data. Patches in this category render visual representations of Pd's internal data structures (scalars, arrays,
lists).
googleimagepyext_52de035fad06d
Type: Python extension — Google image fetching
Uses [pyext] (the Python extension for Pd) to fetch images from Google. Demonstrates cross-language integration
in Pd. Requires pyext external and Python 2/3 installed.
lilscopePd
Type: Oscilloscope / waveform viewer
A lightweight oscilloscope patch for Pd. Displays audio waveforms in real time using Pd's array display or GEM.
Useful as a monitoring tool inside other patches.


Pure Data Patch Collection — Reference Guide
Page 16
bubblesPd
Type: Visual + audio generative patch
A bubbles simulation — either visual bubbles (via GEM/data structures) that generate sound on collision, or a purely
sonic "bubbling" texture patch. Likely crosses audio and visual domains.
shroomsPd
Type: Generative visual + audio
Mushroom-themed generative patch. Like bubblesPd , likely combines visual animation with audio generation,
possibly using GEM or data structure graphics.
waftnestPd
Type: Visual + audio installation patch
"Waftnest" suggests floating, drifting textures. An installation-style patch combining ambient audio generation with
visual elements.
mushrooms&butterfliesPd
Type: Generative visual + audio
A dual-theme generative patch. Thematic pairing of mushrooms and butterflies suggests a nature-inspired generative
environment with layered visual and sonic elements.
MIDI & Controllers
midiout_5617c45e2285f
Type: MIDI output patch
A utility patch demonstrating or implementing MIDI output from Pd. Uses [noteout] , [ctlout] , or [pgmout]
objects to send MIDI to external devices.
MEH-SYSTEM_1.0_(DJ-MEH-version)_55a7a4db784b2
Type: DJ performance system
A complete DJ performance system built in Pd. "DJ-MEH" version suggests an artist-specific configuration. Likely
includes decks, loops, effects, and crossfader.


Pure Data Patch Collection — Reference Guide
Page 17
Loops & Live Performance
ALFALOOP_0.1.2_5429940b609c6
Type: Audio looper
ALFALOOP is a looping patch for Pd. Version 0.1.2 is an early but functional release. Implements
record/overdub/playback loop functionality — similar conceptually to hardware loopers like the Boss RC series.
madloop1o
Type: Loop processor
A "mad" loop processor — likely implements destructive or chaotic loop manipulation, time-stretching, or
feedback-based looping.
randrezloop1
Type: Random resonant loop
A looping patch with randomized resonance or resampling. "Rez" suggests filter resonance is a central modulation
target.
studio1_25g
Type: Studio / multi-track patch
A studio-style multi-element patch. The 25g suffix may indicate a version build or a 25-gram weight reference
(unlikely). More probably a version tag for a complex studio environment.
sixtracking1
See [Effects & Processing](#effects--processing) above.
Single-Patch Compositions & Artworks
Hedy_lamarr_5b0b56136ce2c.pd
Type: Composed piece / artwork


Pure Data Patch Collection — Reference Guide
Page 18
Named after Hedy Lamarr (1914–2000), the Hollywood actress and inventor of frequency-hopping spread spectrum
communication. A tribute patch — possibly implements frequency-hopping or spread-spectrum audio concepts.
keiko okami_5b0c094d30c81.pd
Type: Composed piece / tribute
Named after Keiko Okami — possibly a tribute or commissioned work. May reference the Japanese video game
■kami (■■) or a person named Keiko Okami.
Look at me and let go of my existence
_598a43a9d0dc5_59c5d0cb9221e.pd
Type: Conceptual / artistic composition
A poetically titled single composition patch. The dual hex identifiers suggest two uploaded versions merged. The title
suggests an introspective or contemplative artwork.
lovelettertodeath_51a0ec2fab4b5.tar.gz
Type: Artistic package / composition
Packaged as a tarball — likely a multi-file artistic work. The title is a direct conceptual piece: a "love letter to death"
implying themes of mortality, transience, and beauty.
Ecstasy_autoplayer-68F.pd_5dbca0d5094dd
Type: Self-playing composition
An autoplayer — a patch that performs itself without human input. "Ecstasy" as title suggests an intense emotional
character. The 68F suffix may reference a pitch (F4 = 349 Hz) or internal identifier.
background2_51b0e74cd92e7.pd
Type: Background ambience generator
A background soundscape patch for installation or compositional use. Likely produces continuously evolving ambient
textures.
roppongi_52dc10f9bd6ec.pd
Type: Composed piece — Roppongi theme


Pure Data Patch Collection — Reference Guide
Page 19
Named after the Roppongi district of Tokyo, known for its nightlife and art galleries. Suggests a composed or
generative piece inspired by Japanese urban culture.
tonalandatonal_51e3670fef36b.pd
Type: Compositional study — tonal/atonal contrast
A patch explicitly exploring the contrast between tonal (key-centered) and atonal (non-key-centered) music. An
analytical or compositional exercise.
Composition4_52005b7d65c7d.pd
See [Generative & Algorithmic](#generative--algorithmic) above.
Utilities & Tools
vvd
Type: Video/visual utility or velocity/volume driver
Ambiguous name. Could be a video driver utility, a velocity-to-volume driver for MIDI, or a custom abbreviation.
Check internal patch for context.
cmck1
Type: CMCK utility / chained message clock
Likely a utility for message clock generation or chained control messages. "CMCK" may stand for
Clock/Message/Control/Key or similar.
dgs1a
Type: DGS utility (revision 1a)
A utility patch whose purpose requires internal inspection. "DGS" may be author initials or a technical abbreviation.
mtl_52dd30b514e9a
Type: Utility / master template
"MTL" could stand for Master Template or similar. A framework patch for organizing larger project patches.


Pure Data Patch Collection — Reference Guide
Page 20
bsts1
Type: Bootstrap / initialization patch
"BSTS" may stand for bootstrap or "basic setup." A initialization or utility patch that sets up common globals, paths, or
message routing for other patches.
strumio_5273cf2c706f3.tar.gz
Type: Strumming instrument / I/O utility
A strumming instrument or I/O utility packaged as a tarball. If an instrument, implements guitar/string strumming
gestures. The io suffix may indicate input/output routing focus.
vat_5240572acd9b2.tar.gz
Type: Audio tool / packaging
Packaged as a tarball. "VAT" may stand for Variable Audio Tool, Virtual Audio Transform, or similar. Multi-file
package — extract to examine.
Notes by Format
Tarball Packages ( .tar.gz )
Several patches are distributed as compressed archives:
  lovelettertodeath_51a0ec2fab4b5.tar.gz
  egregore_linux_56224ffce8ac6.tar.gz
  strumio_5273cf2c706f3.tar.gz
  vat_5240572acd9b2.tar.gz
To extract: tar -xzf filename.tar.gz
These likely contain multi-file patches, externals, or assets (samples, abstractions).
Patch Naming Conventions
Many patches in this collection use the pdpatchrepo.info naming convention:
patchname_[5–13 hex character ID].pd


Pure Data Patch Collection — Reference Guide
Page 21
The hex suffix is the unique identifier from the community patch repository at pdpatchrepo.info . You can often
find the original upload page, author information, and comments by searching the ID on that site or via web archive.
Dependencies Reference
Dependency
Used By
Install Via
Vanilla Pd only
Most patches
N/A
slicerec~ , sliceplay~
SliceJockey-3.0.0
Deken
pyext
googleimagepyext
Deken / manual
GEM
Visual patches (shroomsPd,
bubblesPd etc.)
Deken
iemlib
Various
Deken
cyclone
Various
Deken
else
Various
Deken
OSC
egregore, wii patches
Deken
Running Pure Data
  Download: https://puredata.info/downloads
  Vanilla Pd (recommended for most patches)
  Deken (package manager, built into Pd): Help → Find externals
  Documentation: http://msp.ucsd.edu/Pd_documentation/
Reference compiled April 2026. Patch descriptions based on naming conventions, community documentation, and
repository analysis. Some descriptions are inferred from patch names and context — open individual patches to verify
behavior.
