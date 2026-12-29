# -*- coding: utf-8 -*-
"""
Created on Wed Jan  5 16:27:50 2022
Ex 5.14/315  plot data in two column file
il programma contiene una funzione extract_data
che :
    apre il programma file name
    salta la prima riga
    legge tutte le altre righe
    opera lo split di ogni riga (si suppone ne esistano solo 2)
    riempie due liste  una x una y
    chiude il programma 
    calcola y max e y min
    calcola ymedio
    trasforma la x list ed y list in arrays
    ritorna x ed y arrays 
  dopo la funzione il programma continua con
x,y,ymax,ymin,ymedio =extract_data("xy.dat") nome del file che
 contiene i dati 
plt.plot(x,y)  
@author: utente

"""
import numpy as np
from numpy import *
import matplotlib.pyplot as plt
def extract_data(filename):
    infile = open(filename, "r")
    infile.readline() # skip the first line
    xlist = []
    ylist = []
    for line in infile:
        words = line.split()
        # words[0]: month, words[1]: rainfall
        xlist.append(float(words[0]))
        ylist.append(float(words[1]))
    infile.close()
    ymax=max(ylist)
    ymin=min(ylist)
    ymedio=sum(ylist)/len(ylist)
   
    
   
    x=np.array(xlist)      # Drop the "Year" entry
    y=np.array(ylist)  
    return x,y,ymax,ymin,ymedio

x,y,ymax,ymin,ymedio= extract_data("xy.dat")

plt.plot(x,y)

print(" ymax=", ymax)
print(" ymin=", ymin)
print(" ymedio=", ymedio)

