# -*- coding: utf-8 -*-
"""
Created on Mon Aug 29 17:00:20 2022

@author: Utente
"""
from math import *
v0=float(input("inserire v0    v0=..."))
g=9.81
n=int(input("inserire n    n=..."))
deltat=(2*v0/(n*g))

print("****************")
y=[]
t=[]
z=[]
for i in range (n+1):
    posiz=v0*i*deltat-4.9*(i*deltat)**2
    #print (i*deltat)
    y.append(posiz)
    t.append(i*deltat)
   
    
#table=[]
print("  t      y")
for time,p in zip(t,y) :  
    print("%5.2f %5.1f"  % (time,p))
print("-------------")    