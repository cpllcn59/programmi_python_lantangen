# -*- coding: utf-8 -*-
"""
Created on Wed Apr  3 12:13:07 2024

P(x)=-1/2+2*x**1000)=T(x))

vengono costruite 2 funzioni che restituiscono
il polinomio P(x) utilizzando:
    
 -   un dizionario 
    
 -   una lista
    
    
@author: Utente
"""

D={0:-0.5, 100:2}
def P(x):
    sum=0
    for d in D:
        sum+=D[d]*x**d
    return sum  
  
C=[0]*101
C[0]=-0.5
C[100]=2
def T(x):
    sum=0
    for i in range(len(C)):
        sum+=C[i]*x**i
    return(sum)    