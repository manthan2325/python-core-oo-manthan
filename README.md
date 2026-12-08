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
