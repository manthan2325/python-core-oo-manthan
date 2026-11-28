from decimal import Decimal
from typing import Literal

def ship_cost(
        service: Literal['Standard', 'Express'],
        weightkg: float,
        zone: Literal['local','national'],
        insured: bool = False
) -> Decimal:

    if service == 'Standard':
        base = Decimal('40')
        rate = Decimal('12')
    else:
        base = Decimal('90')
        rate = Decimal('20')

    total = base + (rate * Decimal(str(weightkg)))

    if zone == 'national':
        total = total * Decimal('1.5')

    if insured:
        total = total * Decimal('1.02')

    return total.quantize(Decimal('0.00'))


result = ship_cost(service='Express',weightkg=5,zone='national',insured=True)

print(result)
