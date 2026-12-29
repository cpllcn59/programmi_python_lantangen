# -*- coding: utf-8 -*-
"""
Created on Thu Nov 10 15:19:19 2022

@author: utente
"""

class Account:
    def __init__(self, name, account_number, initial_amount, transactions):
        self.name = name
        self.no = account_number
        self.balance = initial_amount
        self.transactions = transactions

    def deposit(self, amount):
        self.balance += amount
        self.transactions += 1

    def withdraw(self, amount):
        self.balance -= amount
        self.transactions += 1

    def get_balance(self):
        return self.balance

    def dump(self):
        s = f"{self.name},{self.no}, balance={self.balance}, transactions={self.transactions}"
        print(s)