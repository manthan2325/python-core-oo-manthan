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

### Problem 12.2 - Fixtures and Temporary Files for a Sales Report

- Grouped sales totals by region and wrote a sorted CSV.
- Used a `sales_data` fixture and `tmp_path` to verify CSV output in isolated temporary directories.

```bash
python -m pytest -q t12-p02-Sales-Report/src/Sales_Report/test_sales_report.py
```

### Problem 12.3 - Testing a Payment Service with a Mocked Gateway

- Injected a gateway and limited payment attempts to three after timeouts.
- Used `Mock` to verify calls and blocked sockets during payment tests.

```bash
python -m pytest -q t12-p03-Mocked-Payment-Gateway/src/Payment_Service/test_payment_service.py
```
