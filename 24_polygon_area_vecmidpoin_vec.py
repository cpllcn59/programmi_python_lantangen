import numpy as np
from numpy import *
from math import *
y=[]
x=[]
n=int(input(print("inserire il numero di punti")))
for i in range(n):
    a=float(input(print("inserire la x del punto")))
    x.append(a)
    print(x)
    b=float(input(print("inserire la y del punto")))
    y.append(b)

A=1/2*abs(np.dot(x[:-1],y[1:])-np.dot(x[1:],y[:-1]))
print(A)
    
