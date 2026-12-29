# -*- coding: utf-8 -*-
"""
Created on Sat Oct  8 16:09:40 2022
Ex 5.9
@author: Utente
"""

from numpy import *

from matplotlib.pyplot import *
import sys
g=9.81
n=int(sys.argv[1])
figure()
for i in range(1,n+1):
    subplot(3,1,i)
    v0=3+i
    t=linspace(0,2*v0/g,20)
    y=v0*t-g*t**2/2
    
    #y_max=max(y)
    #print(y_max)
    plot(t,y)
    axis([0,2*v0/g,0,max(y)])
show()






#v0=float(sys.argv[3])
#v0=float(input("inserire v0   v0=  "))

#t=float(sys.argv[2])



