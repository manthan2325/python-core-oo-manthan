
"""
Problem: Checkout System
Author: Manthan Hanchate

Test checkout with card, UPI and wallet payments.
"""

from payments import (
    CardPayment,
    UpiPayment,
    WalletPayment,
    checkout
)


methods = [
    CardPayment("1234"),
    UpiPayment("asha@upi"),
    WalletPayment(balance=700)
]

results = checkout(methods, 500)

print(results)
