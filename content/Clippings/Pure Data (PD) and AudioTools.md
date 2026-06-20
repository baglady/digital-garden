---
title: "Pure Data (PD) and AudioTools"
source: "https://www.pschatzmann.ch/home/2024/02/28/pure-data-pd-and-audiotools/"
author:
  - "[[pschatzmann]]"
published: 2024-02-28
created: 2026-04-11
description: "Pure Data (or just “Pd”) is an open source visual programming language for multimedia. Pure Data is developed by Miller Puckette since 1996 and you can find it on his official website along with the Read more"
tags:
  - music-gear
  - "clippings"
---
**Pure Data** (or just “Pd”) is an open source **visual programming language for multimedia**. Pure Data is developed by Miller Puckette since 1996 and you can find it on [his official website](https://msp.ucsd.edu/) along with the official documentation and other related resources.

I wanted to have the possibility to run **PD patches on microcontrollers**. In order to achieve this I am using the **hvcc hcompiler** that can translate a pd file to c and c++ code.

To test the functionality, I was using this minimal PD patch which creates a 220 hz sine tone and outputs it to the left channel of the DAC:

![image](https://github.com/pschatzmann/arduino-audio-tools/assets/2078916/c2e0f48e-5418-46b5-bd94-188b3b3033e9)

A detailed description on how you can **create and run your own patches** can be found in the [Wiki of the AudioTools](https://github.com/pschatzmann/arduino-audio-tools/wiki/Pure-Data) project.

Of cause you need to use the latest version of the [AudioTools](https://github.com/pschatzmann/arduino-audio-tools) library!