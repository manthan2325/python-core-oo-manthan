
"""
Problem: Tax Calculator Using Registry Decorator
Author: Manthan Hanchate

Calculate regional taxes using registered tax policies.
"""

from abc import ABC, abstractmethod
from decimal import Decimal
from money import Money


# Stores all registered tax policies
tax_registry = {}


class UnknownRegionError(Exception):
    pass


# Decorator to register tax policies
def register(region):
    def decorator(policy_class):
        tax_registry[region] = policy_class
        return policy_class

    return decorator


class TaxPolicy(ABC):

    @abstractmethod
    def tax_rate(self):
        pass

    def calculate(self, amount):
        tax = amount.amount * self.tax_rate()
        tax = tax.quantize(Decimal("0.01"))

        return Money(tax, amount.currency)


@register("IN")
class IndiaTax(TaxPolicy):

    def tax_rate(self):
        return Decimal("0.18")


@register("AE")
class UaeTax(TaxPolicy):

    def tax_rate(self):
        return Decimal("0.05")


@register("US-CA")
class CaliforniaTax(TaxPolicy):

    def tax_rate(self):
        return Decimal("0.0725")


def tax_for(region, amount):
    if region not in tax_registry:
        raise UnknownRegionError(
            f"Tax policy for '{region}' is not available"
        )

    policy = tax_registry[region]()

    return policy.calculate(amount)
