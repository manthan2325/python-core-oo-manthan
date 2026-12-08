
"""
Problem: Testing Insurance Premium Engine
Author: Manthan Hanchate

Demonstrate premium calculation for health and motor policies.
"""

from policy import HealthPolicy, MotorPolicy


health = HealthPolicy(
    age=45,
    sum_insured=500000,
    smoker=True
)

motor = MotorPolicy(
    idv=600000,
    ncb_pct=20
)

print(health.premium())
print(motor.premium())
