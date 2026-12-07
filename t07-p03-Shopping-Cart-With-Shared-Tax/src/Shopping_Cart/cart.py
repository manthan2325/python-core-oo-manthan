"""
Problem: 7.3 - Shopping Cart with Shared Tax Configuration
Author: Manthan Hanchate

Create a shopping cart with shared GST configuration,
item management, and automatic price calculations.
"""

class Cart:

    TAX_RATE = 0.08


    def __init__(self):
        self.items =[]

    def add_item(self,name,price,quantity):
        item = (name,price,quantity)
        self.items.append(item)

    @classmethod
    def from_items(cls,items):
        cart = cls()

        for item in items:
            name = item[0]
            price = item[1]
            quantity = item[2]

            cart.add_item(name,price,quantity)

        return cart


    @staticmethod
    def format_money(amount):
        return f"${amount : .2f}"


    @property
    def subtotal(self):

        total = 0

        for item in self.items:
            price = item[1]
            quantity = item[2]
            total += price * quantity

        return total

    @property
    def tax(self):
        return self.subtotal * Cart.TAX_RATE

    @property
    def total(self):
        return self.subtotal + self.tax