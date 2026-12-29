# -*- coding: utf-8 -*-
"""
Created on Tue Feb 25 18:44:13 2025

@author: Utente
"""
#import scipy.integrate
#import scipy.integrate as spi
import numpy as np
from scipy.integrate import *
print('Single integral computed by SciPy quad')
print('Example using the  quad  function')
print('Integral of 2xe^-x from x=1 to x=5')
def f(x):
    return np.sin(x)
#integrand = lambda x : 2 * x * np.exp(-x)
a = 0.
b = np.pi/2.

result, error = quad(f, a, b)
print("Result is ", result, "with error ", error)