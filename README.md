# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Setup

Use Python 3.11 or newer. The examples use the standard library.

## Task Update

### Problem 11.1 - ATM Withdrawal Flow

- Used `try`, `except`, and `else` to validate the requested amount.
- Returned a message for successful withdrawals, invalid amounts, and insufficient funds.

```bash
python t11-p01-ATM-Withdrawal/src/ATM_Withdrawal/atm.py
```

### Problem 11.2 - Safe CSV Upload Processing with Clean-up

- Processed valid payment rows and reported invalid rows with their CSV line numbers.
- Used a context manager to close the file and `finally` to remove the upload lock.

```bash
python t11-p02-Safe-CSV-Upload/src/CSV_Upload/csv_upload.py
```

### Problem 11.3 - Consistent API Error Responses

- Mapped application exceptions to a shared response format and used a generic message for internal errors.
- Chained gateway timeouts to `ServiceUnavailable` and logged the original cause separately from the response body.

```bash
python t11-p03-API-Error-Responses/src/API_Errors/api_errors.py
```

### Problem 11.4 - Bulk Customer Import with ExceptionGroup

- Validated each customer record and collected all validation errors in an `ExceptionGroup`.
- Reported successful imports and handled `ValueError` and `KeyError` groups with `except*`.

```bash
python t11-p04-Bulk-Customer-Import/src/Customer_Import/customer_import.py
```

### Problem 11.5 - Order Fulfillment with Rollback of Completed Steps

- Ran fulfillment actions in order and compensated completed steps in reverse after a failure.
- Recorded action and compensation results and continued rollback after compensation errors.

```bash
python t11-p05-Order-Fulfillment-Rollback/src/Order_Fulfillment/saga.py
```
