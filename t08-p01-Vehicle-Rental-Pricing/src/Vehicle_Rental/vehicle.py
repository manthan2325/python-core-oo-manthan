
"""
Problem: Vehicle Rental System
Author: Manthan Hanchate

Implement vehicle rental pricing using inheritance
and method overriding.
"""


class Vehicle:

    def __init__(self,name,rate):
        self.name = name
        self.rate = rate

    def rent_cost(self,days):

        return self.rate * days

class Car(Vehicle):

    INSURANCE_RATE = 300

    def __init__(self,name):
        super().__init__(name,2000)

    def rent_cost(self,days):
        rental_amount = super().rent_cost(days)

        insurance_amount = self.INSURANCE_RATE * days

        return rental_amount + insurance_amount

class Bike(Vehicle):

    def __init__(self,name):
        super().__init__(name,1000)