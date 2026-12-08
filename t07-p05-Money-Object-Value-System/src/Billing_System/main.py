from decimal import Decimal
from money import Money, CurrencyMismatchError

a = Money(Decimal('100.00'), 'INR')
b = Money(Decimal('50.50'), 'INR')

print(a + b)
print(a * 3)
print(sorted([a, b]))

try:
    usd = Money(Decimal('1'), 'USD')
    print(usd + a)

except CurrencyMismatchError as error:
    print("CurrencyMismatchError:", error)

# Testing subtraction
print(a - b)

# Testing equality
print(a == b)

# Testing immutability
try:
    a.amount = Decimal('500')
except AttributeError as error:
    print("AttributeError:", error)

# Testing sets
money_set = {a, b, a}
print(money_set)

# Testing dictionary keys
money_dict = {a: "First amount", b: "Second amount"}
print(money_dict[a])