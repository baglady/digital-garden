---
title: "RNBO on Patchbox OS - Patchbox OS"
source: "https://community.blokas.io/t/rnbo-on-patchbox-os/4135"
author:
  - "[[Giedrius]]"
published: 2022-11-16
created: 2026-04-12
description: "Here’s a quick guide on how to setup RNBO runner on Patchbox OS. There is some compatibility improvements that could be made, we might see that done at some point in the future. Set up Cycling 74’s APT server by runni…"
tags:
  - music-gear
  - "clippings"
---
[Giedrius](https://community.blokas.io/u/giedrius)

Here’s a quick guide on how to setup [RNBO runner](https://github.com/Cycling74/rnbo.oscquery.runner) on Patchbox OS. There is some compatibility improvements that could be made, we might see that done at some point in the future.

1. Set up Cycling 74’s APT server by running the following commands (make sure to copy the entire length):
	```
	curl https://raw.githubusercontent.com/Cycling74/rnbo.oscquery.runner/main/config/apt-cycling74-pubkey.asc | gpg --dearmor | sudo dd status=none of=/usr/share/keyrings/apt-cycling74-pubkey.gpg
	echo "deb [signed-by=/usr/share/keyrings/apt-cycling74-pubkey.gpg] https://c74-apt.nyc3.digitaloceanspaces.com bullseye main extra" | sudo dd status=none of=/etc/apt/sources.list.d/cycling74.list
	```
2. Install `rnbooscquery` and `rnbo-runner-panel`:
	```
	sudo apt update
	sudo apt install -y rnbooscquery rnbo-runner-panel
	```
3. Fix up `pi` user in RNBO’s.service file by overriding.service config:
	```
	sudo cp /usr/lib/systemd/system/rnbooscquery.service /etc/systemd/system/
	# Change User=pi to User=patch and hit ctrl+x, then y to save.
	sudo nano /etc/systemd/system/rnbooscquery.service
	# Reload the config and restart the service.
	sudo systemctl daemon-reload
	sudo systemctl restart rnbooscquery
	```
4. Disable Patchbox’s Jack service, as it would conflict with RNBO runner. (in the future RNBO should be made to connect to the shared preconfigured server if available, otherwise start its own)
	```
	sudo systemctl disable --now jack
	# Do enable instead of disable to get it back
	```

Now the system should be discoverable among the Export Targets in Max, if connected to very same network.

You’ll have to [configure the audio](https://rnbo.cycling74.com/learn/configuring-audio-on-the-raspberry-pi) regardless of settings you already had in `patchbox` config utility.