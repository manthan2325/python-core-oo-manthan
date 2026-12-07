
"""
Problem: T05-P06 - Bank Account Management
Author: Manthan Hanchate

Create a bank account class to manage deposits,
withdrawals, and balance validation.
"""


class Account:

    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance


    def deposit(self,amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")
         
        self.balance += amount

    def withdraw(self,amount):

        if amount <= 0:
            raise ValueError("Amount must be positive")
        
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        
        self.balance -= amount
