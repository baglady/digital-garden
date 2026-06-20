---
title: "ambitools"
source: "https://www.sekisushai.net/ambitools/docs/joystick2osc.html"
author:
published:
created: 2026-04-16
description: "Tools for 3D Sound Field Synthesis using Higher Order Ambisonics."
tags:
  - music-gear
  - "clippings"
---
## Joystick2OSC

This tool enables to drive the encoders ([Encoder](https://www.sekisushai.net/ambitools/docs/encoder.html), [Stereo Encoder](https://www.sekisushai.net/ambitools/docs/stereo_encoder.html)) and panners ([Panner](https://www.sekisushai.net/ambitools/docs/panner.html), [Stereo Panner](https://www.sekisushai.net/ambitools/docs/stereo_panner.html))

![Composants](https://www.sekisushai.net/ambitools/assets/docs/joystick.jpg)

Figure 1: Playstation®-like joystick.

with a joystick as in Fig.[1](#joystick) to control the source trajectories as in a video game.

Technically, it is a [Pure Data](https://puredata.info/) patch that reads data from a USB HID controllers and converts it into Open Sound Control (OSC) data compatible with the aforementioned tools.

## Pure Data required libraries

The following Pure Data libraries are required for the Joystick2OSC patch to work properly:

- [Cyclone](https://puredata.info/downloads/cyclone)
- [Hid](https://puredata.info/downloads/hid)
- [IEMnet](https://puredata.info/downloads/iemnet)
- [OSC](https://puredata.info/downloads/osc)

## Running the patch

To run the patch, plug your USB HID controller and follow the following steps as indicated at the top of the patch

![Composants](https://www.sekisushai.net/ambitools/assets/docs/joystick2osc.png)

Figure 2: The differents patch settings.

as visible in Fig.:

1. Click to print in the PureData console the joystick ID number,
2. Report this number in the corresponding message box,
3. Edit the OSC sending address,
4. Enter the number of sources to control,
5. Send the general bang to initialize everything,
6. Turn ON the OSC messages.

## Using the joystick

The patch is designed for a Playstation®-like joystick as in Fig.[1](#joystick), and drives the sources position in a Cartesian coordinate system (although Spherical coordinates are also transmitted through OSC). The following table shows the use of the different buttons on the joystick in Fig.[1](#joystick):

| Button | Use |
| --- | --- |
| `Left joystick` | Controls the x $x$ $x$ -axis (left-right) and y $y$ $y$ -axis (top-bottom). |
| `Right joystick` | Controls the z $z$ $z$ -axis (top-bottom). |
| `Start` | Resets the source at initial position (x,y,z)=(1,0,0) $(x,y,z)=(1,0,0)$ $(x, y, z) = (1, 0, 0)$. |
| `Select` | Selects the source to control in a circular way. For example, if there are S $S$ $S$ sources to control, each time the Select button is pressed, the i+1 mod S $i+1 mod S$ $i+1~\text{mod}~S$ source is selected and can be controlled with the joysticks, the i mod S $i mod S$ $i~\text{mod}~S$ source is left at its position and recalled from there afterwards. |
| `L1` | Low speed mode: the `Left joystick` and `Right joystick` drive each coordinates at a speed of 1 $1$ $1$ m/s. The source is reset at initial position (x,y,z)=(1,0,0) $(x,y,z)=(1,0,0)$ $(x, y, z) = (1, 0, 0)$ when pressing `L1`. |
| `R1` | High speed mode: the `Left joystick` and `Right joystick` drive each coordinates at a speed of 10 $10$ $10$ m/s. The source is reset at initial position (x,y,z)=(1,0,0) $(x,y,z)=(1,0,0)$ $(x, y, z) = (1, 0, 0)$ when pressing `R1`. |

## OSC messages details

The i $i$ $i$ -th source position in Cartesian and Spherical coordinates are sent to the OSC address set with the following syntax:

| Coordinate | OSC | Min value | Max value |
| --- | --- | --- | --- |
| x $x$ $x$ (m) | `x_i` | −∞ $−∞$ $-\infty$ | +∞ $+∞$ $+\infty$ |
| y $y$ $y$ (m) | `y_i` | −∞ $−∞$ $-\infty$ | +∞ $+∞$ $+\infty$ |
| z $z$ $z$ (m) | `z_i` | −∞ $−∞$ $-\infty$ | +∞ $+∞$ $+\infty$ |
| r $r$ $r$ (m) | `radius_i` | 0 | +∞ $+∞$ $+\infty$ |
| θ $θ$ $\theta$ (∘ $∘$ $^\circ$) | `azimuth_i` | \-180 | 180 |
| ϕ $ϕ$ $\phi$ (∘ $∘$ $^\circ$) | `elevation_i` | \-90 | 90 |

It can therefore drive the controllers ot the ([Encoder](https://www.sekisushai.net/ambitools/docs/encoder.html), [Stereo Encoder](https://www.sekisushai.net/ambitools/docs/stereo_encoder.html)) and panner ([Panner](https://www.sekisushai.net/ambitools/docs/panner.html), [Stereo Panner](https://www.sekisushai.net/ambitools/docs/stereo_panner.html)) tools compiled in Cartesian or Spherical coordinate system.