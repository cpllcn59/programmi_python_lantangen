# -*- coding: utf-8 -*-
"""
Created on Wed Oct 12 18:49:55 2022


Ex 5.10 pag 317 Lantangen


il programma ,preliminarmente ,legge i valori contenuti 
nei file density_water.dat e density_air.dat
si noti che i valori vengono convertiti in float

si passa poi a definire la funzione fit che:
    
    crea i coefficienti polinomiali a partite dai dati x,y 
    usando tali coefficienti nella funzione
     poli1d genera un polinomio di best fit
     infine sviluppa un grafico che viene lanciato da
     console a esempio 
     
     fit(x,y,2) 
     
         o
     fit((ta,da,1))
     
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

tw=[]
dw=[]
infile = open('density_water.dat', 'r')
infile.readline() # salta la prima riga
infile.readline() # salta la prima riga
infile.readline() # salta la prima riga
infile.readline() # salta la prima riga

for line in infile:
    words=line.split()
    tw.append(float(words[0]))
    dw.append(float(words[1]))

x=np.array(tw)
y=np.array(dw)

infile.close()

ta=[]
da=[]
infile = open('density_air.dat', 'r')
infile.readline() # salta la prima riga
infile.readline() # salta la prima riga
infile.readline() # salta la prima riga
infile.readline() # salta la prima riga

for line in infile:
    words=line.split()
    ta.append(float(words[0]))
    da.append(float(words[1]))

ta=np.array(ta)
da=np.array(da)

infile.close()





def fit(x,y,deg):
    coeff=polyfit(x,y,deg)
    p=poly1d(coeff)
    y_fitted=p(x)
    plot(x,y,'ro',x,y_fitted,'b-')
    xlabel(' t °C')
    if deg==1:
        ylabel(' air density')
    elif deg==2:
        ylabel(' water density')
    else:
        print('  il valore deve essere \n  1 o 2 affiche sull_asse verticale \n compaia il corretto nome dell grand_fisica ')
    
        
    
