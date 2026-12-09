
"""
Problem: Test Airline Pricing Strategies
Author: Manthan Hanchate
"""

from pricing import (
    LastMinute,
    EarlyBird,
    Loyalty,
    price
)


def test_last_minute_and_loyalty():
    context = {
        "days_to_departure": 3,
        "tier": "Gold"
    }

    strategies = [
        EarlyBird(),
        LastMinute(),
        Loyalty()
    ]

    assert price(5000, context, strategies) == 6650.0


def test_early_bird_discount():
    context = {
        "days_to_departure": 90,
        "tier": "Silver"
    }

    strategies = [
        EarlyBird(),
        LastMinute(),
        Loyalty()
    ]

    assert price(5000, context, strategies) == 4250.0


def test_no_discount_or_surcharge():
    context = {
        "days_to_departure": 30,
        "tier": "Silver"
    }

    strategies = [
        EarlyBird(),
        LastMinute(),
        Loyalty()
    ]

    assert price(5000, context, strategies) == 5000.0
