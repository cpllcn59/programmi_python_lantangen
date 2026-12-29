
"""
Created on wensday Jan  12 17:00:00 2022

1.     si importano numpy e math ( matplotlib non serve)

2.     si creano due vettori nulli di n+1 elementi (zeri)

3.     interessante la strategia usata per implementare le componenti di 

        tali vettori:       +str(i)+
        
4.       si introduce il valore di x  : xp 
         dove verrà calcolata la interpolazione
        
        
5.      si creano le due funzioni:   L_k(k,xp,x)  e p_L(xp,yp,x)   


6 il valore di interpolazione cercato  è   p_L(xp,yp,x)   
  
     
@author: User
"""
# Lagrange Interpolation

# Importing NumPy Library

from math import *
import numpy as np
from numpy import *
import matplotlib.pyplot as plt
 

# Reading number of unknowns
def f(x):
    return sin(x)

resolution=1001    
n = int(input('Enter number of data points: '))
xmin = float(input('Enter xmin       xmin=  : '))
xmax = float(input('Enter xmax       xmax=  : '))


xp=linspace(xmin,xmax,n)
yp = f(xp)

# Reading data points 
"""
print('Enter data for x and y: ')
for i in range(n):
    x[i] = float(input( "x["+str(i)+"]="))
    y[i] = float(input( "y["+str(i)+"]="))
"""
# Reading interpolation point
#xp = float(input("Enter interpolation point: "))




def L_k(k,xp,x):
     p = 1
       
     for j in range(n):
             if j != k:
                 p = p * (xp - x[j])/(x[k] - x[j])
     return p 
       
def p_L(xp,y,x):
     pL=0
     for k in range(n):
         pL+=y[k]*L_k(k,xp,x)
     return pL         


x=np.linspace(xmin,xmax,1001)
y=np.zeros(1001)
xplot=x
for i in range(1001):
    x=x[i]
    y[i]=p_L(xp,yp,x)
    
    # Set interpolated value initially to zero

# Implementing Lagrange Interpolation
 

# Displaying output

# possibili verifiche

#k=1
#print(L_k(k, xp, x))