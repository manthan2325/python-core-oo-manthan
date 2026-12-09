
"""
Problem: Airline Pricing Strategy
Author: Manthan Hanchate

Apply different pricing rules to calculate the final airfare.
"""


class PricingStrategy:

    def apply(self, amount, context):
        raise NotImplementedError


class LastMinute(PricingStrategy):

    def apply(self, amount, context):
        if context["days_to_departure"] <= 7:
            return amount * 1.40

        return amount


class EarlyBird(PricingStrategy):

    def apply(self, amount, context):
        if context["days_to_departure"] > 60:
            return amount * 0.85

        return amount


class Loyalty(PricingStrategy):

    def apply(self, amount, context):
        if context["tier"] == "Gold":
            return amount * 0.95

        return amount


def price(base, context, strategies):
    amount = base

    for strategy in strategies:
        amount = strategy.apply(amount, context)

    return round(amount, 2)
