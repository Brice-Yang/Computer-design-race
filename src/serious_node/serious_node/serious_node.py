import os

import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from tencentcloud.common import credential
from tencentcloud.common.exception.tencent_cloud_sdk_exception import (
    TencentCloudSDKException,
)
from tencentcloud.common.profile.client_profile import ClientProfile
from tencentcloud.common.profile.http_profile import HttpProfile
from tencentcloud.sms.v20210111 import models, sms_client


def _get_required_env(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing environment variable: {name}")
    return value


class Serious_node(Node):
    def __init__(self, name):
        super().__init__(name)
        self.get_logger().info("serious_node ready!")
        self.sub_send_message = self.create_subscription(
            Bool, "sendMessage", self.recv_warn_callback, 2
        )

    def recv_warn_callback(self, msg):
        self.Serious = msg.data
        self.get_logger().info("warning message received")
        if self.Serious:
            try:
                cred = credential.Credential(
                    _get_required_env("TENCENT_SECRET_ID"),
                    _get_required_env("TENCENT_SECRET_KEY"),
                )
                http_profile = HttpProfile()
                http_profile.reqMethod = "POST"
                http_profile.reqTimeout = 30
                http_profile.endpoint = "sms.tencentcloudapi.com"

                client_profile = ClientProfile()
                client_profile.signMethod = "TC3-HMAC-SHA256"
                client_profile.language = "en-US"
                client_profile.httpProfile = http_profile

                client = sms_client.SmsClient(cred, "ap-guangzhou", client_profile)
                req = models.SendSmsRequest()
                req.SmsSdkAppId = _get_required_env("TENCENT_SMS_APP_ID")
                req.SignName = _get_required_env("TENCENT_SMS_SIGN_NAME")
                req.TemplateId = _get_required_env("TENCENT_SMS_TEMPLATE_ID")
                req.TemplateParamSet = []
                req.PhoneNumberSet = [
                    number.strip()
                    for number in _get_required_env("TENCENT_SMS_PHONE_NUMBERS").split(",")
                    if number.strip()
                ]
                req.SessionContext = ""
                req.ExtendCode = ""
                req.SenderId = ""
                client.SendSms(req)
            except (RuntimeError, TencentCloudSDKException) as err:
                self.get_logger().error(str(err))

        self.get_logger().info("sms dispatch finished")
        self.Serious = False


def main(args=None):
    rclpy.init(args=args)
    serious_node = Serious_node("serious_node")
    rclpy.spin(serious_node)
    rclpy.shutdown()
