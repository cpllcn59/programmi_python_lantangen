# -*- coding: utf-8 -*-
"""
Created on monday ottobre 2022

il programma Ex 5.16 pag 316 di Lantangen
legge la temperatura su un file del tipo

Temperatura data
----------------
il programma:
    -legge i dati relativi  a due file.data
    - salta le prime 4 righe
    - fa i grafici delle due densità/temp
    - utilizza un suplot

Problema riscontrato: l'ordinamento in y è invertito'

Author: Weiyun Lu

"""
import numpy as np
from numpy import *
import matplotlib.pyplot as plt
from matplotlib.pyplot import *

tw=[]
dw=[]
infile = open('density_water.dat', 'r')
infile.readline() # salta la prima riga
infile.readline() # salta la seconda riga
infile.readline() # salta la terza riga
infile.readline() # salta la quarta riga
for line in infile:
    words=line.split()
    tw.append(words[0])
    dw.append(words[1])

dw=array(dw)
#dw=sort(dw)
print(dw)
tw=array(tw)
print(tw)
#print(dw)
#print(tw)
infile.close()
#print(dw)


ta=[]
da=[]
infile = open('density_air.dat', 'r')
infile.readline() # salta la prima riga
infile.readline() # salta la seconda riga
infile.readline() # salta la terza riga
infile.readline() # salta la quarta riga
for line in infile:
    words=line.split()
    ta.append(words[0])
    da.append(words[1])
da=array(da)
ta=array(ta)
#print(d)
figure()
subplot(2,1,1)
plot(ta,da,'r')
xlabel('temp °C')
ylabel('dens air')

#subplot(3,1,2)
subplot(2,1,2)
plot(tw,dw,'ob')
xlabel('temp °C')
ylabel('dens water')
show()


infile.close()
