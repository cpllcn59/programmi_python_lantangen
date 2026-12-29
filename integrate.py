"""
Created on Mon Sep 12 11:11:40 2022
questo  programma consente di calcolare da Terminal 
- l'integrale midpoint_integration
inserendo la funzione integranda come STRINGA' argv[1]
gli estremi a e b  come numeri argv[2]  ed argv[3]

ad esempio inserendo nella command line :
    integrate.py  "x"  0  2
    
risulterà:
    integral of x on [0,2] with n=200:  2
@author: utente
"""
def midpoint_integration(f, a, b,n):
    h = (b - a)/float(n)
    I = 0
    for i in range(n):
        I += f(a + i*h + 0.5*h)
    return h*I

from math import *
from math import pi
import sys
f = sys.argv[1]
a = eval(sys.argv[2])
b = eval(sys.argv[3])
n = 200
code="""
def g(x):
    return %s
""" %f
exec(code)
In=midpoint_integration(g,a,b,n)
print("Integral of %s on [%g  %g] with n=%d:    %g" %(f,a,b,n,In))















