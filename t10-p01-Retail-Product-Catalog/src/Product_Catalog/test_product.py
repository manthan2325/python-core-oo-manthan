
"""
Problem: Test Immutable Product Catalog
Author: Manthan Hanchate
"""

import pytest
from dataclasses import FrozenInstanceError

from product import Product


def test_sort_products_by_price():
    items = [
        Product("P3", "Mouse", 499),
        Product("P1", "Keyboard", 1299),
        Product("P2", "Cable", 99)
    ]

    result = [p.name for p in sorted(items, key=lambda p: p.price)]

    assert result == ["Cable", "Mouse", "Keyboard"]


def test_product_is_immutable():
    product = Product("P3", "Mouse", 499)

    with pytest.raises(FrozenInstanceError):
        product.price = 1
