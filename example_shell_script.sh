#!/bin/sh

# Example of a script that stops a service using the e-Paper device (e.g. Bjorn),
# then clears the display, and then shuts down the OS.
#
# This, or part of this, could be initiated by a GPIO button via interrupt.

sudo service bjorn stop
python3 clear_epd.py
sudo shutdown -h now
