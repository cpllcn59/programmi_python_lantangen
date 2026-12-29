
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

from math import *
import numpy as np
from numpy import *
import matplotlib.pyplot as plt
 
# Lagrange Interpolation

# Importing NumPy Library


# Reading number of unknowns
n = int(input('Enter number of data points: '))

# Making numpy array of n & n x n size and initializing 
# to zero for storing x and y value along with differences of y
x = np.zeros((n))
y = np.zeros((n))


# Reading data points
print('Enter data for x and y: ')
for i in range(n):
    x[i] = float(input( "x["+str(i)+"]="))
    y[i] = float(input( "y["+str(i)+"]="))


# Reading interpolation point
xp = float(input("Enter interpolation point: "))

# Set interpolated value initially to zero
yp = 0

# Implementing Lagrange Interpolation
def L_k(k,xp,x):
    p = 1
    
    for j in range(n):
            if j != k:
                p = p * (xp - x[j])/(x[k] - x[j])
    return p       
def p_L(xp,yp,x):
    pL=0
    for k in range(n):
        pL+=y[k]*L_k(k,xp,x)
    return pL    
   # yp = yp + p * y[i]    

# Displaying output
print("Interpolated value at %.3f is %.3f." % (xp, p_L(xp,yp,x)))

# possibili verifiche

#k=1
#print(L_k(k, xp, x))















