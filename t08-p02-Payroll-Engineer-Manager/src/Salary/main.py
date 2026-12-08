
from salary import Engineer, Manager

engineer = Engineer('Asha', 80000, bonus_pct=10)
manager = Manager('Ravi', 100000, team_size=5)

print(engineer.monthly_pay())
print(manager.monthly_pay())




