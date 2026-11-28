
from typing import TypedDict, Literal, get_type_hints, get_origin, get_args


# Define payment event schema
class PaymentEvent(TypedDict):
    event_id: str
    amount: int
    currency: Literal['INR', 'USD']
    metadata: dict[str, str]


def validate(payload: dict, schema: type) -> list[str]:

    errors = []

    # Get schema field names and their types
    hints = get_type_hints(schema)

    # Check every field in the schema
    for field, expected_type in hints.items():

        # Check if field is missing
        if field not in payload:
            errors.append(f"{field}: missing required field")
            continue

        value = payload[field]

        # Handle Literal types
        if get_origin(expected_type) is Literal:
            allowed_values = get_args(expected_type)

            if value not in allowed_values or type(value) not in {
                type(item) for item in allowed_values
            }:
                options = ", ".join(str(item) for item in allowed_values)
                errors.append(
                    f"{field}: expected one of {options}, got {value}"
                )

        # Handle dictionary types
        elif get_origin(expected_type) is dict:
            key_type, value_type = get_args(expected_type)

            if not isinstance(value, dict):
                errors.append(
                    f"{field}: expected dict, got {type(value).__name__}"
                )
            else:
                for key, item in value.items():
                    if not isinstance(key, key_type):
                        errors.append(
                            f"{field}: expected dictionary keys of type "
                            f"{key_type.__name__}, got {type(key).__name__}"
                        )
                    if not isinstance(item, value_type):
                        errors.append(
                            f"{field}: expected dictionary values of type "
                            f"{value_type.__name__}, got {type(item).__name__}"
                        )

        # Handle normal data types
        elif not isinstance(value, expected_type) or (
            expected_type is int and isinstance(value, bool)
        ):
            errors.append(
                f"{field}: expected {expected_type.__name__}, "
                f"got {type(value).__name__}"
            )

    return errors


# Sample input
payment = {
    'event_id': 123,
    'amount': '500',
    'currency': 'EUR'
}

# Validate payment
result = validate(payment, PaymentEvent)

print(result)
