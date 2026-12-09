# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Setup

Use Python 3.11 or newer. Install pytest with `python -m pip install pytest`.

## Task Update

### Problem 12.1 - Table-Driven Tests for a Coupon Engine

- Applied percentage and fixed-value coupon discounts and rejected invalid codes.
- Used parametrized tests for discounts and `pytest.raises()` for an invalid code.

```bash
python -m pytest -q t12-p01-Coupon-Engine/src/Coupon_Engine/test_coupon.py
```
