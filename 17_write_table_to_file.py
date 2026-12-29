# -*- coding: utf-8 -*-
"""
Created on Mon Aug 29 17:00:20 2022

Ex 5.17  page 316  Lantangen

@author: Utente
"""
from math import *
from numpy import *
import numpy as np
import pprint

y=[2,1,0,-1]
x=[0,0.5,1,1.5,2]
#g=np.linspace(1,20,20).reshape(4,5)

table=[]
for a in y:
    for b in x:
        
        table.append(b+2*a)
table=array(table)
table=table.reshape(4,5)
#pprint.pprint (table)

j=0
for i in range (4):
        print('%5.1f %s  %5.2f %5.2f %5.2f %5.2f ' % (y[i],' ', table[i,j],table[i,j+1],table[i,j+2],table[i,j+3]))
print()
print( '  %s %5.2f %5.2f %5.2f %5.2f ' % ( '      ', x[j],x[j+1],x[j+2],x[j+3]))




