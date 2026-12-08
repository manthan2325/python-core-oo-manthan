
"""
Problem: Alert System Using Composition
Author: Manthan Hanchate

Demonstrate composition by keeping alert channels
and priority levels as separate objects.
"""


class EmailChannel:
    name = "EMAIL"


class SmsChannel:
    name = "SMS"


class SlackChannel:
    name = "SLACK"


class Normal:
    label = "NORMAL"


class Urgent:
    label = "URGENT"


class Alert:
    def __init__(self, channel, priority):
        self.channel = channel
        self.priority = priority

    def send(self, message):
        return (
            f"{self.channel.name}"
            f"[{self.priority.label}]: {message}"
        )
