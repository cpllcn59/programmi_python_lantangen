
"""
Created on wensday Jan  14 11:00:00 2022

EX 5.25/321

1.     si importano numpy , math,  matplotlib 

2.     si lancia il programma

3. nella shell IIpython si inseriscono:
     -x un array o lista contenente i valori della x noti
    
     - y un array o lista contenente i valori y noti
     
from math import *
    
     
     
@author: cpllcn     python 3.10
Funziona
"""
   
import numpy as np
from numpy import *
from matplotlib.pyplot import *



def L_k(k,xp,x):
     
     p = 1
       
     for j in range(len(xp)):
             if j != k:
                 p = p * (x - xp[j])/(xp[k] - xp[j])
     return p 
       
def p_L(xp,yp,x):
     
     pL=0
     for k in range(len(xp)):
         pL+=yp[k]*L_k(k,xp,x)
     return pL    
 
   
def test_p_L():
    x=linspace(0,pi,6)
    print(x)
    y=sin(x)
    xp=pi/6*1.5
    print(sin(xp))
    print(p_L(xp,y,x))
    if abs(p_L(xp,y,x)-sin(xp))<1E-3:
        print ("test superato")
    else:
        print("test non superato")
def graph(f, n, xmin, xmax, resolution=1001):
    xp = linspace(xmin, xmax, n)
    yp = f(xp)
    Xr = linspace(xmin, xmax, resolution)
    Yr = [p_L(xp,yp,x) for x in Xr]
    plot(xp,yp, 'ob',Xr,Yr,'-r')
    xlabel('x')
    ylabel('f(x)')
    legend(['f(x)', 'Interpolated'])
    grid(True)
"""
def annotate_graph():
    ax = plt.gca()
   
   
if __name__ == '__main__':
    xlist = np.linspace(0, np.pi, 5)
    ylist = np.sin(xlist)
    verbose_verify(xlist, ylist)
    graph(np.sin, 5, 0, np.pi)
    annotate_graph()
    plt.show()  
    
  """ 
    
    
    
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    
 
    