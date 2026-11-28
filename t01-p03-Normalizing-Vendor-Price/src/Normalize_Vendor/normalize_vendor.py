
from decimal import Decimal, InvalidOperation

def normalize_price(value : int | float | str | None) -> Decimal | None:

    if value is None:
        return None

    if not isinstance(value, (int,float,str)) or isinstance(value,bool):
        raise TypeError("Price must be int, float, str or None")

    value = str(value).strip().replace(",","")

    try:
        price = Decimal(value)
        return price.quantize(Decimal("0.00"))
    except InvalidOperation:
        raise ValueError(f"Invalid price value: {value}")


prices = [499,499.5,'499.50',None]

normalized_prices = [normalize_price(price) for price in prices]

print(normalized_prices)

