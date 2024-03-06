#! /usr/bin/env python
# coding=utf-8

import os

from yeelight import Bulb

ip = os.getenv("MIIO_BULB_IP", "192.168.10.9")
token = os.getenv("MIIO_BULB_TOKEN")
if not token:
    raise RuntimeError("Missing environment variable: MIIO_BULB_TOKEN")

Bulb(ip, token).off()
