"""
Problem: T05-P04 - Dynamic Payment Provider Loading
Author: Manthan Hanchate

Load payment providers dynamically based on configuration.
"""

import importlib


# Store the names of supported payment providers
AVAILABLE_PROVIDERS = ["razorpay", "stripe"]


# Custom exception for unknown payment providers
class ProviderNotFoundError(Exception):
    pass


# Load the selected payment provider dynamically
def get_provider(name):

    if name not in AVAILABLE_PROVIDERS:
        available = ", ".join(AVAILABLE_PROVIDERS)

        raise ProviderNotFoundError(
            f"'{name}' not found. Available: {available}"
        )

    module_name = f".providers.{name}"

    provider = importlib.import_module(
        module_name,
        package="payments"
    )

    return provider