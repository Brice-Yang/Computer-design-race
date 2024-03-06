# 远程控制功能
import os

from miio import FanP5

ip = os.getenv("MIIO_FAN_IP", "192.168.31.157")
token = os.getenv("MIIO_FAN_TOKEN")
if not token:
    raise RuntimeError("Missing environment variable: MIIO_FAN_TOKEN")

FanP5(ip, token).on()
print("success")
