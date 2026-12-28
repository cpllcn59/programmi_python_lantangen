# -*- coding: utf-8 -*-
"""
Created on  4 Monday may 2026

@author: Utente
"""
from math import *
import numpy as np
qe=1.6*10**(-19)
me=9.11*10**(-31)
h=6.6261*10**(-34)
epsilon0=8.8542*10**(-12)
i=21
for n in range (1,21):
    E=-me*qe**4/(8*epsilon0**2*h**2)*1/n**2 
   # print ("E(%g)=%e" %(n,E))

E_k=-me*qe**4/(8*epsilon0**2*h**2)

E=np.zeros((5,5))

for i in range (0,5):
    for j in range(0,5):
        E[i][j]=1/(i+1)**2-1/(j+1)**2       

E=E*E_k
print(' Energie emesse nell transizioni elettroniche ')
print(' passaggio dallo stato i a quello j:')
print(' da (1,1), (1,2) , (1,5) ...  a (5,1) ... (5,5)')
print()
for i in range(0,5):
    print(' %9.1e  %9.1e %9.1e %9.1e %9.1e ' %(  E[i][0], E[i][1] ,E[i][2], E[i][3] , E[i][4] ))
    

    
    
    
    
    