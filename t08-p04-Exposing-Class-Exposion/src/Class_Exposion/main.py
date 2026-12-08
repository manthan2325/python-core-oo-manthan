
"""
Problem: Testing Inheritance and Composition
Author: Manthan Hanchate

Run the same test cases against both implementations
to verify that the refactoring preserves behavior.
"""

from Inheritance import (
    SmsAlert,
    EmailAlert,
    UrgentSmsAlert,
    UrgentEmailAlert,
    UrgentSlackAlert,
)

from Composition import (
    Alert,
    SmsChannel,
    EmailChannel,
    SlackChannel,
    Urgent,
    Normal,
)


def test_alerts(alerts):
    expected = [
        "SMS[URGENT]: Disk full",
        "EMAIL[NORMAL]: Weekly report",
        "SLACK[URGENT]: Server down",
    ]

    actual = [alert.send(message) for alert, message in alerts]

    assert actual == expected
    print("All tests passed!")


# Inheritance implementation
inheritance_tests = [
    (UrgentSmsAlert(), "Disk full"),
    (EmailAlert(), "Weekly report"),
    (UrgentSlackAlert(), "Server down"),
]

# Composition implementation
composition_tests = [
    (Alert(SmsChannel(), Urgent()), "Disk full"),
    (Alert(EmailChannel(), Normal()), "Weekly report"),
    (Alert(SlackChannel(), Urgent()), "Server down"),
]


print("Testing inheritance:")
test_alerts(inheritance_tests)

print("\nTesting composition:")
test_alerts(composition_tests)

print("\nComposition sample output:")
print(Alert(SmsChannel(), Urgent()).send("Disk full"))
print(Alert(EmailChannel(), Normal()).send("Weekly report"))
