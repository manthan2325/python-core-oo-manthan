
"""
Problem: Checkout with Card, UPI and Wallet
Author: Manthan Hanchate

Demonstrate duck typing using multiple payment methods.
"""


class CardPayment:

    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        fee = amount * 0.02
        total = amount + fee

        return (
            f"Card ****{self.card_number[-4:]} "
            f"charged {amount:.2f} (fee {fee:.2f})"
        )


class UpiPayment:

    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        fee = 0

        return (
            f"UPI {self.upi_id} paid {amount:.2f} "
            f"(fee {fee:.2f})"
        )


class WalletPayment:

    def __init__(self, balance):
        self.balance = balance

    def pay(self, amount):
        if amount > self.balance:
            return "Insufficient wallet balance"

        self.balance -= amount

        return (
            f"Wallet debited {amount:.2f} "
            f"(balance left {self.balance:.2f})"
        )


def checkout(methods, amount):
    results = []

    for method in methods:
        results.append(method.pay(amount))

    return results
