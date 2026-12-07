"""
Problem: T05-P01 - Signup Form Validators Module
Author: Manthan Hanchate

Provide reusable email and password validation functions.
"""

import re

def email_validator(text: str) -> bool:


      pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"
      return re.fullmatch(pattern, text) is not None


def strong_password(text: str) -> bool:

      has_length = len(text) >= 8
      has_uppercase = any(char.isupper() for char in text)
      has_digit = any(char.isdigit() for char in text)
      has_symbol = any(not char.isalnum() and not char.isspace() for char in text)

      return has_length and has_uppercase and has_digit and has_symbol
