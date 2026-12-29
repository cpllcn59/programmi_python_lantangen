# -*- coding: utf-8 -*-
"""
Lo script:
    
1. importa la classe Polynomial
2.
"""

class Polynomial_exp:
    """   """    
from Polynomial import Polynomial    
def evaluate(x, N):
    from math import factorial
    coef = [1/factorial(k) for k in range(N + 1)]
    p = Polynomial(coef)
    print(f"N: {N:2d}, p({x:05.2f}) = {p(x):f}")
from math import exp
for x in [0.5, 3, 10]:
    print("exact:", exp(x))
    for N in [2, 5, 10, 15, 20, 25]:
        evaluate(x, N)
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        