"""
Problem: Money Type with Currency-Safe Arithmetic
Author: Manthan Hanchate

Create an immutable Money type that supports safe arithmetic,
comparisons, and use in sets and dictionary keys.
"""

from decimal import Decimal


# Custom exception for different currencies
class CurrencyMismatchError(Exception):
    pass


class Money:

    __slots__ = ("amount", "currency")

    def __init__(self, amount, currency):

        if not isinstance(amount, Decimal):
            raise TypeError("Amount must be a Decimal")

        if not isinstance(currency, str) or currency == "":
            raise ValueError("Currency must be a non-empty string")

        # Set values during object creation
        object.__setattr__(self, "amount", amount)
        object.__setattr__(self, "currency", currency)

    # Prevent changes after object creation
    def __setattr__(self, name, value):
        raise AttributeError("Money object is immutable")

    # Add two Money objects
    def __add__(self, other):

        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot add {other.currency} to {self.currency}"
            )

        return Money(self.amount + other.amount, self.currency)

    # Subtract two Money objects
    def __sub__(self, other):

        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot subtract {other.currency} from {self.currency}"
            )

        return Money(self.amount - other.amount, self.currency)

    # Multiply Money by an integer
    def __mul__(self, other):

        if not isinstance(other, int) or isinstance(other, bool):
            raise TypeError("Money can only be multiplied by an integer")

        return Money(self.amount * other, self.currency)

    # Compare two Money objects for equality
    def __eq__(self, other):

        if not isinstance(other, Money):
            return NotImplemented

        return (
            self.amount == other.amount
            and self.currency == other.currency
        )

    # Compare two Money objects
    def __lt__(self, other):

        if not isinstance(other, Money):
            return NotImplemented

        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot compare {other.currency} to {self.currency}"
            )

        return self.amount < other.amount

    # Generate hash so objects can be used in sets and dictionaries
    def __hash__(self):
        return hash((self.amount, self.currency))

    # Display a developer-friendly representation
    def __repr__(self):
        return f"Money({self.amount}, '{self.currency}')"