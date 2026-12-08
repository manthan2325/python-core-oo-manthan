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

### Problem 8.3 - Cooperative Mixins for Hospital Invoice Management

- Created reusable `AuditMixin`, `TimestampMixin`, and `SoftDeleteMixin` classes to provide common invoice functionality.
- Implemented a `Base` class to handle common model initialization and final save operations.
- Created an `Invoice` class using multiple inheritance to combine all the mixins.
- Used `super()` in every `save()` method to ensure cooperative execution across the inheritance chain.
- Used `datetime.now()` to record the invoice creation timestamp.
- Implemented soft deletion by marking records as deleted instead of permanently removing them.
- Used `Invoice.__mro__` to inspect the Method Resolution Order.
- Maintained an execution log to track the order in which each save operation runs.

### Problem 8.4 - Alert System Using Inheritance vs Composition

- Implemented an alert system using inheritance with separate classes for different channel and priority combinations.
- Created alert classes for Email, SMS, and Slack with Normal and Urgent priorities.
- Demonstrated class explosion when combining multiple channels and priority levels through inheritance.
- Refactored the system using composition by creating separate channel and priority objects.
- Implemented a common `Alert` class that accepts channel and priority objects independently.
- Used `send()` to generate alert messages based on the selected channel and priority.
- Created shared test cases to verify that both implementations produce identical outputs.
- Compared inheritance and composition to understand their flexibility, reusability, and maintainability.

### Problem 8.5 - Insurance Premium Engine with Template Method

- Created an abstract `Policy` class to define a common insurance premium calculation workflow.
- Implemented the `premium()` method to execute base premium calculation, risk loading, and discount calculation in a fixed sequence.
- Used abstract methods to allow different insurance products to define their own calculation rules.
- Implemented `HealthPolicy` with a base premium of 1% of the sum insured.
- Applied additional charges for customers aged 40 and above and for smokers.
- Implemented `MotorPolicy` with a base premium of 3% of the Insured Declared Value (IDV).
- Applied the No Claim Bonus (NCB) percentage as a discount on the motor premium.
- Tested both policy types and verified their final premium amounts.
