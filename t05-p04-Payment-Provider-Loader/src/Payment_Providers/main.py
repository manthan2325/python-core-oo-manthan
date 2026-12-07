from payments import get_provider, ProviderNotFoundError


# Select payment provider using configuration
config = {
    "provider": "razorpay"
}

try:

    # Load the selected provider
    provider = get_provider(config["provider"])

    # Process payment
    provider.charge(500)

    # Try loading an unknown provider
    provider = get_provider("paypal")

except ProviderNotFoundError as error:
    print("ProviderNotFoundError:", error)