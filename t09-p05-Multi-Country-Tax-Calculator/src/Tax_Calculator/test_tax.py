
"""
Problem: Test Regional Tax Calculator
Author: Manthan Hanchate
"""

import pytest
from decimal import Decimal

from money import Money
from tax import tax_for, UnknownRegionError


def test_india_tax():
    amount = Money(Decimal("1000.00"), "INR")

    result = tax_for("IN", amount)

    assert result == Money(Decimal("180.00"), "INR")


def test_uae_tax():
    amount = Money(Decimal("1000.00"), "AED")

    result = tax_for("AE", amount)

    assert result == Money(Decimal("50.00"), "AED")


def test_california_tax():
    amount = Money(Decimal("1000.00"), "USD")

    result = tax_for("US-CA", amount)

    assert result == Money(Decimal("72.50"), "USD")


def test_unknown_region():
    amount = Money(Decimal("1000.00"), "INR")

    with pytest.raises(UnknownRegionError):
        tax_for("UK", amount)
