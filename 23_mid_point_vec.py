# -*- coding: utf-8 -*-
"""
Created on Thu Mar 14 17:08:09 2024
a) Write a function midpointint(f, a, b, n) to compute Midpoint rule. Use
a plain Python for loop to implement the sum.

b) Make a vectorized implementation of the Midpoint rule where you compute the
sum by Python’s built-in function sum.

c) Make another vectorized implementation of the Midpoint rule where you compute
the sum by the sum function in the numpy package.

d) Organize the three implementations above in a module file midpoint_vec.py.
Equip the module with one test function for verifying the three implementations.
Use the integral( 2xdx)  tra 2 e 4 = 12 as test case since theMidpoint rule will integrate
such a linear integrand exactly.

e) Start IPython, import the functions from midpoint_vec.py, define some
Python implementation of a mathematical function f.x/ to integrate, and use
the %timeit feature of IPython to measure the efficiency of the three alternative
implementations.
@author: Utente
"""

import numpy as np
from scitools.StringFunction import StringFunction 
from time import time

def midpointint(f,a,b,n):
    t1=time()
    s=0
    h=(b-a)/n
    for i in range(1,n+1):
        s+=f(a-h/2+i*h)
    s=s*h
    t2=time()
    delta=(t2-t1)
    print(delta)
    return(s)
def midpointint_v1(f,a,b,n): # best execution time
    t1=time()
    y=[]
    h=(b-a)/n 
    x=[a-h/2+i*h for i in range (1,n+1)]
    for i in x:
        y.append(f(i))
    valore=sum(y)*h
    t2=time()
    delta=(t2-t1)
    print("tempo impiegato",delta)
    print(valore)
    return valore
def midpointint_v2(f,a,b,n):
    t1=time()
    h=(b-a)/n
    y=[a-h/2+i*h for i in range (1,n+1)]
    y=np.array(y)
    z=f(y)
    val=np.sum(z)*h
    val=float(val)
    t2=time()
    delta=(t2-t1)
    print("tempo impiegato",delta)
    print(val)
    return val

def test_midpointint():
      
    def f(x):
        return 2*x
    scelta=float(input(print(" effettuare la scelta 1 o 2 o 3 .... scelta=...")))
    if scelta==1:
        error= (abs(midpointint_v1(f,2,4,100)-12))           
        if error<0.007:
            print('test riuscito')
        else:
            print ('test non riuscito')    
    elif scelta==2:
        error =(abs(midpointint_v1(f,2,4,100)-12))
        if error<0.005:
            print('test riuscito')
        else:
            print ('test falso')
    elif scelta==3:
        error =(abs(midpointint_v2(f,2,4,100)-12))
        if error<0.005:
            print('test riuscito')
        else:
            print ('test falso') 
    else:
        print("devi scegliere  1 , 2 , o 3)")
# vengono inseriti i valori f,a,b,n
formula=str(input(print('inserire la funzione ') ))
a=float(input(print(' inserire a    a=  ')))
b=float(input(print(' inserire b    b=  ')))
n=int(input(print(' inserire n      n=  '))) 
f=StringFunction(formula) 
# costruzione lista valori x
x=[]
h=(b-a)/n  
for i in range (1,n+1):
    x.append(a-h/2+i*h)
#print(x)  


"""
z=f(y)
print(z)
#print(z)
val=sum(z)*h
print(val)
#print(valore)

"""