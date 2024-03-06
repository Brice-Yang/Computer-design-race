#! /usr/bin/env python
# coding=utf-8

import os

from miio.fan import FanP5

ip = os.getenv("MIIO_FAN_IP", "172.20.10.5")
token = os.getenv("MIIO_FAN_TOKEN")
if not token:
    raise RuntimeError("Missing environment variable: MIIO_FAN_TOKEN")

FanP5(ip, token).off()
