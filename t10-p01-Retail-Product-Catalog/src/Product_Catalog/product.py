
"""
Problem: Immutable Product Catalog
Author: Manthan Hanchate

Create immutable product records and sort them by price.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float
