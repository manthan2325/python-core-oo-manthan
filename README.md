# Python Programming

Python assignments and practice problems completed as part of the
BridgeLabz training program. Assignments are taken from Google Classroom (GCR).

## Repository Structure
- `main` : this README with daily task updates
- `feature/*`: topic-wise branches containing the solutions

## Task Update

### Problem T05-P01- Signup Form Validator Module

- Creating reusable Python modules
- Importing functions from another module
- Code reuse across applications
- Input validation

### Problem T05-P02 - Unit Conversion Module

- Created a Python package named `logistics` containing the `units.py` module.
- Defined conversion constants for kilometers to miles and kilograms to pounds.
- Implemented separate functions for distance and weight conversions.
- Used the `sys` module to read command-line arguments.
- Used conditional statements to select the required conversion operation.
- Formatted conversion results to display two decimal places.
- Used the `__name__ == "__main__"` condition to separate library imports from command-line execution.
- Verified that the module can be imported and reused without automatically executing the command-line functionality.

### Problem T05-P03 - E-commerce Toolkit Package Layout

- Organized the e-commerce application into a structured Python package named ecom.
- Divided the package into pricing and inventory sub-packages to separate related functionalities.
- Created individual modules for tax calculation, discount calculation, and stock availability.
- Used __init__.py files to initialize packages and expose selected functions.
- Implemented relative imports to access functions from other modules within the package.
- Exposed calculate_total() through the top-level ecom/__init__.py file.
- Used a for loop to calculate the total price of multiple products.
- Tested direct module imports and top-level package imports using Python command-line execution.

### Problem T05-P04 - Dynamic Payment Provider Loading

- Created separate modules for Razorpay and Stripe inside the payments/providers package.
- Implemented a common charge() function in each provider module to process payments.
- Used importlib.import_module() to dynamically load payment providers based on the configuration value.
- Created get_provider() to select and return the required payment provider module.
- Used a list to maintain the names of supported payment providers.
- Created a custom ProviderNotFoundError exception to handle unsupported provider names.
- Used join() to display all available providers in the error message.
- Avoided importing all payment provider modules at application startup.

### Problem T05-P05 - Circular Import Resolution

- Created two interdependent modules, `accounts.py` and `transactions.py`, to reproduce a circular import error.
- Observed how partially initialized modules cause `ImportError` when two modules import each other.
- Implemented Fix A by extracting shared `Account` and `Transaction` classes into a separate `types.py` module.
- Implemented Fix B using `typing.TYPE_CHECKING` and string annotations to avoid runtime imports used only for type hints.
- Used `TYPE_CHECKING` to allow static type checkers to resolve type dependencies without executing circular imports.
- Tested both solutions by importing the modules independently.
- Used mypy to verify static type correctness.
- Preferred the shared types approach because it creates a clearer dependency structure when multiple modules use the same data models.
