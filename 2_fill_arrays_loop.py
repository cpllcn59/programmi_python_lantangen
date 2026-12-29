# -*- coding: utf-8 -*-
"""
Created on Fri Oct  7 12:21:35 2022
vectorized function
N.B. gira con numpy e non con math 
@author: Utente
"""
from matplotlib.pyplot import *
import numpy as np
from numpy import *
def h(x): 
    return 1/sqrt(2*pi)*exp(-x**2/2)
x= linspace(-4,4,41)
y=h(x)
for i in range(len(x)):
    print("%5.3f %5.3f" %(x[i],y[i]))
plot(x,y)
