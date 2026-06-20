---
title: "make an octophonic panner"
source: "https://matthewolden.co.uk/?p=1339"
author:
published:
created: 2026-04-12
description:
tags:
  - music-gear
  - "clippings"
---
great quick hack to get a sound in octophonicaly panning.

i attach this [soundcard](https://www.amazon.co.uk/dp/B07ZFBJVZ7/ref=sspa_dk_detail_6?psc=1&pd_rd_i=B07ZFBJVZ7&pd_rd_w=oH0C2&pf_rd_p=6d92f084-6b53-4a72-8a21-38df421e4a59&pd_rd_wg=LYGwI&pf_rd_r=AEEEHDTXX848GPPNRFY2&pd_rd_r=5a7d96a7-6c67-4623-bc03-de42afb007df&spLa=ZW5jcnlwdGVkUXVhbGlmaWVyPUEzTDJRV0w1Q1NOQlpMJmVuY3J5cHRlZElkPUEwODQzOTA0UzZDQklFOTdYSEQwJmVuY3J5cHRlZEFkSWQ9QTAxNTMwNjUxUEJLQko0R1dJWkpLJndpZGdldE5hbWU9c3BfZGV0YWlsX3RoZW1hdGljJmFjdGlvbj1jbGlja1JlZGlyZWN0JmRvTm90TG9nQ2xpY2s9dHJ1ZQ==)

then download this patch

[octophonic.pd](https://matthewolden.co.uk/wp-content/uploads/2021/01/octophonic.pd_.zip)

open the patch in pd theres a couple of paths we need to sort out. first got to find external and download audiolab

[![kdsjkf](https://matthewolden.co.uk/wp-content/uploads/2021/01/kdsjkf-1024x929.jpg)](https://matthewolden.co.uk/wp-content/uploads/2021/01/kdsjkf.jpg)

then tell file path where to find it

[![Untitledjjjjj](https://matthewolden.co.uk/wp-content/uploads/2021/01/Untitledjjjjj-1024x658.jpg)](https://matthewolden.co.uk/wp-content/uploads/2021/01/Untitledjjjjj.jpg)

notice it also has got ceamcc in its file path

next sort out the audio ins and outs for the sound card. Bring up the Audio settings.

[![gdfgd](https://matthewolden.co.uk/wp-content/uploads/2021/01/gdfgd.jpg)](https://matthewolden.co.uk/wp-content/uploads/2021/01/gdfgd.jpg)

then open the patch. the sound comes in thru the adc then gets spacialised by the control. You could add a joystick or a graphics tablet to this…it looks rough but it workss just tidy it up. You could get the pi to start up and go directly into this patch…..you have a left and right input,so you could use two of these…just copy and paste

the patch has its own volume control, and you can record off the results.Also theres a bit on there from the ceammc library that’ll let you save your settings. Double click where directed to bring up the speaker array (which you can rearrange!).

[![Untitledkkkk](https://matthewolden.co.uk/wp-content/uploads/2021/01/Untitledkkkk-1024x552.jpg)](https://matthewolden.co.uk/wp-content/uploads/2021/01/Untitledkkkk.jpg)

[![Untitledj](https://matthewolden.co.uk/wp-content/uploads/2021/01/Untitledj-1024x718.jpg)](https://matthewolden.co.uk/wp-content/uploads/2021/01/Untitledj.jpg)