
"""
Problem: T05-P03 - E-commerce Package Structure
Author: Manthan Hanchate

Provide reusable inventory stock checking functionality.
"""


# Check whether the requested quantity is available
def is_available(stock, quantity):
    if stock >= quantity:
        return True

    return False
