#! /usr/bin/env python
# coding=utf-8

import os

from miio.chuangmi_plug import PlugV3

ip = os.getenv("MIIO_SMART_PLUG_IP", "192.168.10.8")
token = os.getenv("MIIO_SMART_PLUG_TOKEN")
if not token:
    raise RuntimeError("Missing environment variable: MIIO_SMART_PLUG_TOKEN")

PlugV3(ip, token).off()
