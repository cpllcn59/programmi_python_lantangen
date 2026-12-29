# -*- coding: utf-8 -*-
"""
Created on Sat Aug 22 15:24:07 2026

@author: utente
"""

class Quadratic:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def value(self, x):
        return self.a*x**2 + self.b*x + self.c

    def table(self, L, M, n):
        import numpy as np

        s = np.linspace(L, M, n)

        print(f"{'x':>10} {'f(x)':>10}")
        for i in s:
            print(f"{i:10.2f} {self.value(i):10.2f}")

"""

def table(self, L, M, n):
        import numpy as np

        s = np.linspace(L, M, n)

        for i in s:
            print(i, self.value(i))
            
            
            """