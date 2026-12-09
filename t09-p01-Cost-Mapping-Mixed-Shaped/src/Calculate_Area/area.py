
"""
Problem: Flooring Cost Estimator for Mixed Room Shapes
Author: Manthan Hanchate

Calculate areas of different shapes and estimate flooring cost.
"""

import math


class Shape:

    def area(self):
        raise NotImplementedError("Subclasses must implement area()")


class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return float(self.length * self.width)


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * self.radius * self.radius, 2)


class Triangle(Shape):

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return float(0.5 * self.base * self.height)


def estimate_cost(shapes, rate_per_sqm):
    areas = []

    for shape in shapes:
        areas.append(shape.area())

    total_area = round(sum(areas), 2)
    cost = round(total_area * rate_per_sqm, 2)

    return areas, total_area, cost
