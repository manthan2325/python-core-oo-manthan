"""
Problem: T05-P03 - E-commerce Package Structure
Author: Manthan Hanchate

Expose the main pricing functionality through the ecom package.
"""

from .pricing.tax import gst
from .pricing.discount import apply_discount

def calculate_total(prices, gst_rate=0.18):

    total = 0

    for price in prices:
        total = total + price

    tax_amount = gst(total, gst_rate)

    final_amount = total + tax_amount

    return round(final_amount, 2)

