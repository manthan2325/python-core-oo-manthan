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