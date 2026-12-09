from dataclasses import FrozenInstanceError

from product import Product

if __name__ == "__main__":
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99),
    ]
    print(
        [product.name for product in sorted(items, key=lambda product: product.price)]
    )
    try:
        setattr(items[0], "price", 1)
    except FrozenInstanceError as error:
        print(f"{type(error).__name__}: {error}")
