
""" questo programma 
a partire da una lista data di coppie di punti
crea una funzione a gradinata
essa nel primo intervallo assume il primo valore di y e così via
l'ultimo valore di y non è usato'
dopo aver lanciato il programma 
nella shell si inserisce un valore di x con il comando fun(x)
il risultato è il valore di y della coppia (x,y) con x coppia <= x inserito
nella fun 
"""
import numpy as np
from matplotlib.pyplot import *
import matplotlib.pyplot as plt
"""
def h(x):
    if x<0:
        return 0
    elif x>=0:
        return 1

def HI(x,L,R):
    return h(x-L)*h(R-x)
"""
data=[(0,1),(1,2),(2,4),(4,3),(7,6)]
def fun(x):
    n=0
    for a in data:
        n+=1
    
    if x> data[n-1][0]:
        print("valore troppo grande")
    elif x< data[0][0]:
        print("valore troppo piccolo")   
    elif data[0][0]<x<data[1][0]:
        return data[0][1]
    elif data[1][0]<x<data[2][0]:
        return data[1][1]
    elif data[2][0]<x<data[3][0]:
        return data[2][1]
 
    
x=np.linspace(0,7,300)
def Hv(x):
    r=np.zeros(len(x))
    r[x>=0]=1
    return(r)


def Hlmv(x,l,m):
    return Hv(x-l)*Hv(m-x)
plot((data[0][0],data[0][0]),(data[0][0],data[0][1]))
for i in range(4):
    
    plt.plot (x,Hlmv(x,i,i+1)*data[i][1])
    plt.draw()
    plt.axis([data[0][0],data[4][0],-0.1,7])
    
    
   