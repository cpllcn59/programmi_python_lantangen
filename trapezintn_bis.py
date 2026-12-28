# area sottesa ad una funzione
# calcolata in modo approssimato con trapezi
from math import *
def f(x):
    2*x
n=int(input(print("inserire un numero naturale   n=")))
a=float(input(print("inserire a          a=")))
b=float(input(print("inserire b            b=")))
#f=print("inserire f(x) con sympy")
d=(b-a)/n
s=0

def trapezint1(f,a,b):
    
    
    i1=b-a
    i2=f(a)+f(b)
    i3=i1*i2/2
    return(i3)

for i in range(1,n+1):
    b=a+d
    s=s+trapezint1(f,a,b)
    a=a+d
print(s)    
    
