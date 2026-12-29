# -*- coding: utf-8 -*-
"""
Created on Mon Mar  4 11:16:07 2024

@author: Utente
"""


from matplotlib.pyplot import *
from numpy import *

a=float(input(print('inserire   a    a= ')))
n=int(input(print('inserire   n    n= ')))
x=linspace(-a,a,n)
def H(x):
    return (0 if x < 0 else 1)
def H_loop(x):
    r = zeros(len(x))
    for i in range(len(x)):
        r[i] = H(x[i])
    return r
plot(x,H_loop(x))
show()