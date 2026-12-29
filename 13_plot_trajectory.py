"""
ex5.13/314
nella riga di comando  cml si digita:

plot:trajectory.py   y0  theta   v0
 
 
 
 """


import  matplotlib.pyplot  as plt 
#from scitools import *
import numpy as np
from numpy import *
from numpy.lib.scimath import *
#y0=3
import sys
g=9.81
teta=float(sys.argv[1])
y0=float(sys.argv[2])
v0=float(sys.argv[3])
x=linspace(0,8*v0/g,20)
def f(x):
    return x*tan(teta)-g*x**2/(2*v0**2*cos(teta)**2)+y0
y=f(x)
print(y)
plt.plot(x,y)
plt.show()






    





