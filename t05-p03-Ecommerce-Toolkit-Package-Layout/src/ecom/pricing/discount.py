
"""
Problem: T05-P03 - E-commerce Package Structure
Author: Manthan Hanchate

Provide reusable discount calculation functionality.
"""


# Calculate price after applying discount
def apply_discount(amount, discount_rate=0):
    discount = amount * discount_rate
    return amount - discount
