# -*- coding: utf-8 -*-
"""
Created on Tue Feb 20 15:56:08 2024

@author: Utente
"""

import sys
t=float(sys.argv[1])
v0=float(sys.argv[2])
g=9.81
y=v0*t-0.5*g*t**2
print(y)