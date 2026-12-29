# -*- coding: utf-8 -*-
"""
Created on Mon Sep 12 11:11:40 2022
questo  programma consente di calcolare da Terminal 
- l'integrale midpoint_integration
inserendo la funzione integranda come STRINGA' argv[1]
gli estremi a e b  come numeri argv[2]  ed argv[3]

ad esempio inserendo nella command line :
    4_18_integrate2.py  "x"  0  2
    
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

n = 200
#formula=fo
a=float(input("inserire  a... a=..."))
b=float(input("inserire  b... b=..."))

f='x*x'

def f(x):
    return x**2

In=midpoint_integration(f,a,b,n)
print("Integral of f(x) in  [%g , %g] with n=%d is :    %g" %(a,b,n,In))




















