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

### Problem 4.3 - Flexible Notification Dispatch System

- Used a function with positional arguments to accept the notification channel and message.
- Used `*args` to accept multiple recipients dynamically.
- Used default arguments to set the notification priority to `'normal'`.
- Used `**kwargs` to accept additional metadata such as region and ticket ID.
- Used a `for` loop to create a separate dispatch record for each recipient.
- Used dictionary operations to copy metadata into every dispatch record.
- Used a list to store and return all notification dispatch records.

### Problem 4.4 - Dynamic Discount Rule Engine

- Created rule factory functions `percent_off()`, `flat_off()`, and `min_price()` to generate different discount rules.
- Used inner functions to perform percentage discounts, flat discounts, and minimum price validation.
- Used `return` to return inner functions from the outer functions.
- Used closures to remember values from outer functions even after the outer functions finish execution.
- Used first-class functions to store discount functions in a list and pass them as arguments.
- Used a `for` loop to apply discount rules sequentially to the product price.
- Used a function pipeline to calculate the final discounted price without writing separate conditions for every campaign.

**Industry Skill Learned:** First-class functions, closures, and function pipelines for building flexible and reusable discount systems.

### Problem 4.5 - Retry and TTL Cache Decorators

- Used decorators to add retry and caching functionality to an exchange-rate API function.
- Used closures to create reusable decorator functions with configurable parameters.
- Used `functools.wraps` to preserve the original function's metadata.
- Implemented `@retry(times=3)` to retry API calls when transient failures occur.
- Implemented `@ttl_cache(seconds=60)` to cache successful API responses for 60 seconds.
- Used a dictionary to store function arguments, successful results, and cache timestamps.
- Injected clock and sleep functions to make retry and cache behavior testable without real waiting.
- Used a counter to track the actual number of calls made to the underlying API.
- Applied decorators together to avoid repeated paid API calls and handle temporary failures.

**Industry Skill Learned:** Using closures, decorators, caching, retries, and dependency injection to build reliable and efficient API integrations.