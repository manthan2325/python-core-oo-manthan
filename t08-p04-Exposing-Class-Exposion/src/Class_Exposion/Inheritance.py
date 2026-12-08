
"""
Problem: Alert System Using Inheritance
Author: Manthan Hanchate

Demonstrate how combining alert channels and priorities
through inheritance can lead to class explosion.
"""


class Alert:
    channel = ""
    priority = ""

    def send(self, message):
        return f"{self.channel}[{self.priority}]: {message}"


class EmailAlert(Alert):
    channel = "EMAIL"
    priority = "NORMAL"


class SmsAlert(Alert):
    channel = "SMS"
    priority = "NORMAL"


class SlackAlert(Alert):
    channel = "SLACK"
    priority = "NORMAL"


class UrgentEmailAlert(Alert):
    channel = "EMAIL"
    priority = "URGENT"


class UrgentSmsAlert(Alert):
    channel = "SMS"
    priority = "URGENT"


class UrgentSlackAlert(Alert):
    channel = "SLACK"
    priority = "URGENT"
