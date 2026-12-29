"""
ex5.13/314
 dati inseriti da tastiera:
 y0
 v0
 angolo teta
 """


import  matplotlib.pyplot  as plt 
#from scitools import *
import numpy as np
from numpy import *
from numpy.lib.scimath import *
#y0=3
g=9.81
teta=float(input(print("inserire teta   teta =   ")))
y0=float(input(print("inserire xo    y0=   ")))
v0=float(input(print("inserire v0     v0=  ")))
x=linspace(0,8*v0/g,20)
def f(x):
    return x*tan(teta)-g*x**2/(2*v0**2*cos(teta)**2)+y0
y=f(x)
print(y)
plt.plot(x,y)






    





