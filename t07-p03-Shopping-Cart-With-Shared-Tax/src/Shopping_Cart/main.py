
from cart import Cart

cart = Cart.from_items([
    ('Pen', 10, 5),
    ('Notebook', 50, 2)
])

print(cart.subtotal, cart.tax, cart.total)
