# -*- coding: utf-8 -*-
"""
Created on Wed Oct 12 18:49:55 2022
Ex 5.21 lantangen
il programma ,preliminarmente ,legge i valori contenuti 
nei file density_water.dat e density_air.dat
si noti che i valori vengono convertiti in float

si passa poi a definire la funzione fit che:
    crea i coefficienti polinomiali a partite dai dati x,y 
    usando tali coefficienti nella funzione
     poli1d genera un polinomio di best fit
     infine sviluppa un grafico che viene lanciato da
     console a esempio fit(x,y,2) o fit((ta,da,1))
@author: Utente
"""
import matplotlib.pyplot as plt
from matplotlib.pyplot import *
from numpy import *
import numpy as np
"""xlist=[0,4,15,20,25,37,50,100]
x=array(xlist)
ylist=[999,999,999,998,997,993,988, 958]
y=array(ylist)
"""
acc=[]
dw=[]
infile = open('acc.dat', 'r')
#infile.readline() # salta la prima riga




for line in infile:
    words=line.split()
    acc.append(float(words[0]))
    #dw.append(words[1])

ac_=np.array(acc)
t=[]
for i in range(len(ac_)):
    t.append(i)
    



infile.close()



#plot(t,ac_)




def v(deltat,k):
    s=0
    for i in range(k):
        s+=ac_[i]
    #print(s)
    return(deltat*((ac_[0]+ac_[k])/2+s),s) 
deltat=float(input(print('inserire deltat')))
t=deltat*array(t)   
v=[v(deltat,k) for k in range(len(ac_))]
plot(t,v,'r')










    
