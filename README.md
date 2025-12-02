# Summary
Instructions and a short script to clear the contents of an Inland e-Ink display

# Steps
* Clone the Waveshare e-Paper examples from Github
  * `git clone https://github.com/waveshareteam/e-Paper.git`
* Link the python library into the current directory (parent above the cloned example repo)
  * `ln -s e-Paper/RaspberryPi_JetsonNano/python/lib/waveshare_epd waveshare_epd`
* Run `clear_epd.py`
  * `python3 clear_epd.py`

# Notes
* If something else like bjorn is using the display, shut that down first:  e.g. `sudo service bjorn stop`
