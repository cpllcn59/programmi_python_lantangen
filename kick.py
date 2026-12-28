# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 16:57:39 2022
air resistance
@author: Utente
"""
from math import *
Cd=0.4
rho=1.2
a=0.11
A=pi*a**2

m=0.43
g=9.81
Fg=m*g
V=(float(input("inserire V ... V=   ")))
Fd=0.5*Cd*rho*A*V**2
print("Fg= %g, Fd=  %g"  % (Fg , Fd))
# inserire due valori di velocità : 
#10 m/*s (circa 35 km/h)
# 35m/s circa 110 km/h