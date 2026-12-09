
"""
Problem: Flooring Cost Estimator
Author: Manthan Hanchate

Test flooring cost calculation using different room shapes.
"""

from area import Rectangle, Circle, Triangle, estimate_cost


shapes = [
    Rectangle(5, 4),
    Circle(2),
    Triangle(base=6, height=3)
]

areas, total_area, cost = estimate_cost(shapes, rate_per_sqm=50)

print("areas =", areas)
print("total_area =", total_area)
print("cost =", cost)
