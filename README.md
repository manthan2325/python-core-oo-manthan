# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Setup

Use Python 3.11 or newer. Install pytest with `python -m pip install pytest`.

## Task Update

### Problem 10.1 - Retail Product Catalog Records

- Created a `Product` class using Python's `@dataclass` decorator.
- Used `frozen=True` to make product objects immutable.
- Stored product details: SKU, name, and price.
- Sorted products by price using Python's `sorted()` function and a lambda expression.
- Verified that modifying a frozen product attribute raises `FrozenInstanceError`.
- Wrote pytest test cases to validate sorting and immutability.

```bash
python t10-p01-Retail-Product-Catalog/src/Product_Catalog/main.py
python -m pytest -q t10-p01-Retail-Product-Catalog
```

### Problem 10.2 - Patient Record with Safe Defaults

- Used a dataclass with an independent allergy list for each patient.
- Demonstrated that adding an allergy to one patient leaves the other patient's list empty.

```bash
python t10-p02-Patient-Record/src/Patient_Record/patient.py
```

### Problem 10.3 - Order with Validated Line Items

- Validated line-item quantities and prices in `__post_init__`.
- Calculated the order total from the current line items with `Order.total`.

```bash
python t10-p03-Validated-Line-Items/src/Order_Validation/order.py
```

### Problem 10.4 - Application Configuration Loader

- Used `Config.from_dict()` to keep recognized fields and log unknown keys.
- Serialized configuration with `asdict()` and demonstrated changing a copy with `dataclasses.replace()`.

```bash
python t10-p04-Application-Configuration/src/Application_Config/config.py
```

### Problem 10.5 - Event-Sourced Account with Typed Events

- Created frozen, slotted, keyword-only deposit and withdrawal events.
- Used a registry to deserialize typed events and replayed one account's events to derive its balance.

```bash
python t10-p05-Event-Sourced-Account/src/Account_Events/account_events.py
```
