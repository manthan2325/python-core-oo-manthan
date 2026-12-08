# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Task Update

### Problem 7.1 - Bank Account Management

- Created an `Account` class to manage bank account details.
- Used `__init__()` to initialize the account owner and balance.
- Implemented `deposit(amount)` to add money to the account.
- Implemented `withdraw(amount)` to withdraw money from the account.
- Added validation to reject zero and negative amounts.
- Used `ValueError` when the withdrawal amount exceeds the available balance.
- Updated the account balance after successful deposits and withdrawals.

### Problem 7.2 - Employee Directory Record

- Created an `Employee` class to store employee ID, name, department, and salary.
- Used `__init__()` to initialize employee details.
- Implemented `__str__()` to display employee information in a simple, human-readable format.
- Implemented `__repr__()` to display all employee attributes in a detailed format.
- Used `print()` to demonstrate the human-readable representation.
- Used `repr()` to demonstrate the developer-friendly representation.

### Problem 7.3 - Shopping Cart with Shared Tax Configuration

- Created a `Cart` class to manage shopping items and their prices.
- Used a class attribute `TAX_RATE` to maintain a common GST rate for all carts.
- Used an instance list to store individual cart items with their names, prices, and quantities.
- Implemented `add_item()` to add products to the shopping cart.
- Used `@classmethod` to create a cart directly from an existing list of items.
- Used `@staticmethod` to format monetary values into currency format.
- Implemented `@property` methods to calculate subtotal, tax, and final total automatically.
- Ensured GST calculations use the shared tax configuration.

### Problem 7.4 - Parking Lot Management System

- Created a `ParkingLot` class to manage parking capacity and vehicle records.
- Used a dictionary to store ticket IDs and vehicle registration numbers.
- Implemented `park()` to assign unique, increasing ticket IDs.
- Implemented `leave()` to remove vehicles and calculate parking fees.
- Set the parking charge to ₹30 per hour using a class attribute.
- Created `LotFullError` for handling situations when no parking slots are available.
- Created `InvalidTicketError` for handling invalid ticket IDs.
- Used the `@property` decorator to calculate available slots as a read-only property.
- Maintained parking records to ensure accurate slot availability.

### Problem 7.5 - Money Type with Currency-Safe Arithmetic

- Created a custom `Money` class to represent monetary values with currency information.
- Used Python's `Decimal` type to maintain precision in financial calculations.
- Implemented operator overloading using `__add__()`, `__sub__()`, and `__mul__()` for arithmetic operations.
- Added currency validation to prevent arithmetic between different currencies.
- Created a custom `CurrencyMismatchError` exception.
- Implemented `__eq__()` and `__lt__()` to support equality checks and sorting.
- Used `__hash__()` to make Money objects usable in sets and dictionary keys.
- Implemented `__repr__()` to provide detailed object representations.
- Enforced immutability to prevent monetary values and currencies from being modified after object creation.
