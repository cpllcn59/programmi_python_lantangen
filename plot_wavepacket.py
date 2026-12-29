
# -*- coding: utf-8 -*-
"""
Created on Sat Jan  8 19:18:04 2022

@author: User
"""

from math import *
import numpy as np
from numpy import *
import matplotlib.pyplot as plt
 


n=int(input(print(" inserire un numero naturale    n=")))

x=np.linspace(-4,4,n)

t=0
def f(x,t):
    return exp(-(x-3*t)**2)*sin(3*pi*(x-t))

y=f(x,t)

plt.plot(x,y,"g-")



    
