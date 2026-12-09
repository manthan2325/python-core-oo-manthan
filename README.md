# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Task Update

### Problem 9.1 - Flooring Cost Estimator for Mixed Room Shapes

- Created a parent `Shape` class with a common `area()` method.
- Implemented `Rectangle`, `Circle`, and `Triangle` subclasses with their respective area calculations.
- Used method overriding to provide shape-specific area implementations.
- Developed an `estimate_cost()` function to calculate flooring expenses for a collection of different shapes.
- Used polymorphism to calculate areas without checking individual object types.
- Calculated individual areas, combined area, and total flooring cost based on the given rate per square metre.
- Used rounding to display area and cost values to two decimal places.
- Verified the output using a mixture of rectangular, circular, and triangular shapes.

### Problem 9.2 - Checkout with Card, UPI and Wallet

- Implemented three payment classes: `CardPayment`, `UpiPayment`, and `WalletPayment`.
- Added a 2% transaction fee for card payments.
- Implemented UPI payments without any additional transaction fee.
- Added wallet balance management with automatic deduction after successful payment.
- Included balance validation to prevent wallet payments exceeding the available amount.
- Implemented a common `pay(amount)` method across all payment classes.
- Created a `checkout()` function that processes different payment objects using duck typing.
- Avoided explicit type checking, allowing new payment methods to be introduced without modifying the checkout function.
- Tested all three payment methods with the same checkout amount.

