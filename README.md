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

### Problem 9.3 - Report Exporters Using ABC and a Factory

- Created an abstract `Exporter` class with an abstract `export()` method.
- Implemented `CsvExporter`, `JsonExporter`, and `HtmlExporter` to generate reports in different formats.
- Used inheritance to ensure all exporter classes follow the common interface.
- Created a `get_exporter()` factory function to return the appropriate exporter based on the requested file extension.
- Implemented a custom `UnsupportedFormatError` for unsupported file formats.
- Used Python's `json` module to convert report data into JSON.
- Created test cases to verify CSV, JSON, and HTML exports.
- Tested unsupported formats and confirmed that the abstract `Exporter` class cannot be instantiated directly.
- Used `pytest` to verify the functionality of all implementations.

### Problem 9.4 - Airline Dynamic Pricing Using Strategy Pattern

- Created a `PricingStrategy` base class to define a common interface for different airfare pricing rules.
- Implemented `LastMinute` to increase fares by 40% when departure is within 7 days.
- Implemented `EarlyBird` to provide a 15% discount when departure is more than 60 days away.
- Implemented `Loyalty` to offer a 5% discount to Gold-tier customers.
- Developed a `price()` function to apply multiple pricing strategies in the specified order.
- Used separate strategy classes to keep individual pricing rules independent.
- Tested different departure dates and loyalty tiers using pytest.
- Verified that multiple pricing rules are applied sequentially to calculate the final airfare.

### Problem 9.5 - Regional Tax Calculator Using Registry Decorator

- Created a reusable `Money` class to represent monetary values with currency information.
- Implemented an abstract `TaxPolicy` class to define a common tax calculation structure.
- Created separate tax policy classes for India, UAE, and California.
- Applied GST at 18% for India, VAT at 5% for UAE, and sales tax at 7.25% for California.
- Developed a `@register()` decorator to automatically store tax policy classes in a central registry.
- Implemented `tax_for()` to identify and execute the appropriate regional tax policy.
- Used `Decimal` to maintain accurate financial calculations.
- Added a custom `UnknownRegionError` for unsupported regions.
- Reused the `Money` class for currency-safe monetary calculations.
- Created pytest test cases to verify regional tax calculations and unknown region handling.