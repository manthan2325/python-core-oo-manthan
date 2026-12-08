# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Task Update

### Problem 8.1 - Vehicle Rental System - Inheritance and Method Overriding

- Created a base `Vehicle` class to store vehicle names and daily rental rates.
- Implemented `rent_cost()` to calculate the basic rental amount.
- Created `Car` and `Bike` subclasses that inherit from the `Vehicle` class.
- Used `super()` to initialize parent class attributes and reuse parent methods.
- Set the car rental rate to ₹2,000 per day and bike rental rate to ₹500 per day.
- Added mandatory insurance of ₹300 per day for cars.
- Overrode `rent_cost()` in the `Car` class to include insurance charges.
- Reused the inherited `rent_cost()` method in the `Bike` class without additional charges.

### Problem 8.2 - Payroll for Engineers and Managers

- Created a base `Employee` class to store common employee details such as name and base salary.
- Implemented `monthly_pay()` to return the employee's basic salary.
- Created `Engineer` and `Manager` subclasses using inheritance.
- Used `super().__init__()` to initialize common attributes from the parent class.
- Added a performance bonus percentage for Engineers.
- Calculated the Engineer's bonus based on the base salary.
- Added a team allowance of ₹2,000 per direct report for Managers.
- Overrode `monthly_pay()` in both subclasses to extend the parent's salary calculation.
- Used `super().monthly_pay()` to reuse parent class logic instead of duplicating it.

