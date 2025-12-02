#!/usr/bin/python
# -*- coding:utf-8 -*-
import sys
import os
import time
import logging
print(sys.path)

from waveshare_epd import epd2in13b_V4
import traceback

logging.basicConfig(level=logging.DEBUG)

try:
    logging.info("Clearing Inland e-ink Display")
    
    epd = epd2in13b_V4.EPD()
    logging.info("init and Clear")
    epd.init()
    epd.Clear()
    time.sleep(1)
    
    logging.info("Putting Display in Sleep (power off) mode...")
    epd.sleep()
        
except IOError as e:
    logging.info(e)
    
except KeyboardInterrupt:    
    logging.info("ctrl + c:")
    epd2in13b_V4.epdconfig.module_exit(cleanup=True)
    exit()
