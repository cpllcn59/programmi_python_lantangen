# -*- coding: utf-8 -*-
"""
Created on Tue Mar  5 10:52:57 2024Nv1(x)

@author: Utente


"""


from matplotlib.pyplot import *

from numpy import *
import numpy as np
a=[-1.5+0.1*i for i in range(50)]
#print(a)
x=array(a)
def Nv1(x):
    condition1 = x < 0
    condition2 = np.logical_and(0 <= x, x < 1)
    condition3 = np.logical_and(1 <= x, x < 2)
    condition4 = x >= 2
    r = np.where(condition1, 0.0, 0.0)
    r = np.where(condition2, x, r)
    r = np.where(condition3, 2-x, r)
    r = np.where(condition4, 0.0, r)
    return r
#print(Nv1(x))
plot(x,Nv1(x))
show()