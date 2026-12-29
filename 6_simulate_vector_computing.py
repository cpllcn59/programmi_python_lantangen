# -*- coding: utf-8 -*-
"""
Created on Fri Oct  7 13:01:21 2022
ex 5.7

 dato un array :
    - 1. stampiamo alcuni valori con slicing
    -
@author: Utente
"""

import numpy as np
from numpy import *
w=linspace(0,3,31)
a=w[:]
b=w[:-2]
c=w[::5]
d=w[2:-2:6]
#print(a)
#print(b)
print(d)