# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Daily Task Update

### Problem 4.1 - Forex Currency Converter

- Used a function with default arguments to perform currency conversion.
- Used a nested dictionary to store currency exchange rates.
- Used dictionary keys to retrieve the appropriate conversion rate based on the source and target currencies.
- Used keyword-only arguments (*) to make the service fee an optional named parameter.
  Calculated the converted amount and deducted the optional service fee.
- Used round() to round the final converted amount to 2 decimal places

### Problem 4.2 - Patient BMI Screening

- Used a function to calculate BMI based on the patient's weight and height.
- Used `raise ValueError` to validate inputs and reject non-positive weight or height values.
- Applied the BMI formula to calculate the patient's Body Mass Index.
- Used `if-elif-else` conditions to classify patients as Underweight, Normal, Overweight, or Obese.
- Used `round()` to round the BMI value to 2 decimal places.
- Used a tuple to return multiple values (BMI and category) from a single function.