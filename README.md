# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Task Update

### Problem 9.6 - Immutable Product Catalog Using Dataclass

- Created a `Product` class using Python's `@dataclass` decorator.
- Used `frozen=True` to make product objects immutable.
- Stored product details: SKU, name, and price.
- Sorted products by price using Python's `sorted()` function and a lambda expression.
- Verified that modifying a frozen product attribute raises `FrozenInstanceError`.
- Wrote pytest test cases to validate sorting and immutability.
