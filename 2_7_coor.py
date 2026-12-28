
"""

lo script chiede i due estremi di un intervallo
poi chiede in quante volte n lo si vuole suddividere
restituisce una suddivisione contenente gli estremi e gli
altri n-1 punti  della suddivisione

"""
from math import *
a=float(input("inserire a    a=..."))
b=float(input("inserire b    b=..."))
n=int(input("inserire n    n=..."))
h=(b-a)/n
x=[]
for i in range (n+1):
    v=a+i*h
    print ("%5.2f"%v)
    x.append(v)
print(x)

print("----------------------------------------------")


x=[a+i*h for i in range (n+1)]
print(x)

   

