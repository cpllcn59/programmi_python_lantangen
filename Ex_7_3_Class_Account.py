# -*- coding: utf-8 -*-
"""
Created on Thu Nov 10 15:19:19 2022

@author: utente
"""
from datetime import datetime

class Account:
    def __init__(self, name, account_number, initial_amount, transactions=None):
        self.name = name
        self.no = account_number
        self.initial_amount = initial_amount
        self.transactions = [] if transactions is None else transactions

    def deposit(self, amount):
        ora = datetime.now().strftime("%H:%M:%S")
        d = {"ora": ora, "amount": amount}
        self.transactions.append(d)

    def withdraw(self, amount):
        ora = datetime.now().strftime("%H:%M:%S")
        d = {"ora": ora, "amount": -amount}
        self.transactions.append(d)

    def get_balance(self):
        s = self.initial_amount
        for raw in self.transactions:
            s += raw["amount"]
        return s

    def dump(self):
        print(self.transactions)

    def stampa(self):
        for riga in self.transactions:
            print(f"{riga['ora']:<10} {riga['amount']:>10}")