""" 
il programma:
    
    definisce una funzione di Heaviside vettoriale
    
    definisce una funzione costante a tratti tra l e m
    
    
    infine la grafica
  
    
     (se in linspace al posto di 15 metto 100 ottengo una hat function) 
"""


import glob, os
for filename in glob.glob('tmp*.png'):
    os.remove(filename)






from numpy import *
import numpy as np

from matplotlib.pyplot import *
def Hv(x):
    r=np.zeros(len(x))
    r[x>=0]=1
    #print(r)
    return(r)


def Hlmv(x,l,m):
    print(Hv(x-l)*Hv(m-x))
    return Hv(x-l)*Hv(m-x)




for n in range(2,50,7):
    
    x=linspace(1,5,n)
    plot(x,Hlmv(x,3,5),)
    show()
    input('Press the Return key to quit: ')   


#plot(x,Hv(x))
    
    