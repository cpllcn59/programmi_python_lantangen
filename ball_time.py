# -*- coding: utf-8 -*-
"""
Created on Wed Feb  7 18:48:52 2024

@author: Utente
"""

v0 = 5
g = 9.81
yc = 0.2
from math import *
t1 = (v0 - sqrt(v0**2 - 2*g*yc))/g
t2 = (v0 + sqrt(v0**2 - 2*g*yc))/g
print ('At t=%g s and %g s, the height is %g m.' % (t1, t2, yc))