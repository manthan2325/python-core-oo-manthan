
"""
Problem: Money Class
Author: Manthan Hanchate

Represent money with currency-safe arithmetic.
"""

from decimal import Decimal


class CurrencyMismatchError(Exception):
    pass


class Money:

    def __init__(self, amount, currency):
        if not isinstance(amount, Decimal):
            raise TypeError("Amount must be a Decimal")

        if not isinstance(currency, str) or not currency:
            raise ValueError("Currency must be a non-empty string")

        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise CurrencyMismatchError("Currency mismatch")

        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise CurrencyMismatchError("Currency mismatch")

        return Money(self.amount - other.amount, self.currency)

    def __eq__(self, other):
        if not isinstance(other, Money):
            return False

        return (
            self.amount == other.amount
            and self.currency == other.currency
        )

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise CurrencyMismatchError("Currency mismatch")

        return self.amount < other.amount

    def __hash__(self):
        return hash((self.amount, self.currency))

    def __repr__(self):
        return f"Money({self.amount:.2f}, '{self.currency}')"
