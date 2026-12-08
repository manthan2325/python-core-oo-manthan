
"""
Problem: Insurance Premium Engine with Template Method
Author: Manthan Hanchate

Calculate health and motor insurance premiums using
a common workflow defined in an abstract Policy class.
"""

from abc import ABC, abstractmethod


class Policy(ABC):

    def premium(self):
        base = self.base_premium()
        loading = self.risk_loading(base)
        discount = self.discounts(base)

        return base + loading - discount

    @abstractmethod
    def base_premium(self):
        pass

    @abstractmethod
    def risk_loading(self, base):
        pass

    @abstractmethod
    def discounts(self, base):
        pass


class HealthPolicy(Policy):

    def __init__(self, age, sum_insured, smoker):
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self):
        return self.sum_insured * 0.01

    def risk_loading(self, base):
        loading = 0

        if self.age >= 40:
            loading += base * 0.20

        if self.smoker:
            loading += base * 0.30

        return loading

    def discounts(self, base):
        return 0


class MotorPolicy(Policy):

    def __init__(self, idv, ncb_pct):
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self):
        return self.idv * 0.03

    def risk_loading(self, base):
        return 0

    def discounts(self, base):
        return base * self.ncb_pct / 100
