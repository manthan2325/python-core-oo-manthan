"""
Problem: T05-P05 - Circular Import Resolution
Author: Manthan Hanchate

Store shared bank account and transaction types.
"""

from __future__ import annotations


class Account:

    def __init__(self, account_number):
        self.account_number = account_number
        self.transactions: list[Transaction] = []

    def add_transaction(self, transaction: Transaction):
        self.transactions.append(transaction)


class Transaction:

    def __init__(self, amount, account: Account):
        self.amount = amount
        self.account = account