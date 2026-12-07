
from accounts import Account

acc = Account("Manthan", 1000)


acc.deposit(500)

print(acc.balance)

acc.withdraw(500)

print(acc.balance)


