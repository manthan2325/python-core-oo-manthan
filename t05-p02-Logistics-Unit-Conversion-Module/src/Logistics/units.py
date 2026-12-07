import sys
"""
Problem: T05-P02 - Unit Conversion Module
Author: Manthan Hanchate

Provide reusable distance and weight conversion functions.
Support both module importing and command-line execution.
"""

# Store conversion constants
KM_TO_MILES = 0.621371
KG_TO_LB = 2.20462


# Convert distance from kilometers to miles
def km_to_miles(km):
    return km * KM_TO_MILES


# Convert weight from kilograms to pounds
def kg_to_lb(kg):
    return kg * KG_TO_LB


# Handle command-line input and display conversion result
def main():

    # Check whether the user provided the correct arguments
    if len(sys.argv) != 3:
        print("Usage: python -m logistics.units <value> <km/kg>")
        return

    value = float(sys.argv[1])
    unit = sys.argv[2]

    # Perform conversion based on the given unit
    if unit == "km":
        result = km_to_miles(value)
        print(f"{result:.2f} miles")

    elif unit == "kg":
        result = kg_to_lb(value)
        print(f"{result:.2f} lb")

    else:
        print("Invalid unit. Use km or kg.")


# Run main only when this file is executed as a module
if __name__ == "__main__":
    main()