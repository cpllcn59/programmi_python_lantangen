"""








"""

import  matplotlib.pyplot  as plt 
#from scitools import *
import numpy as np
from numpy import *
#from numpy.lib.scimath import *
g=9.81
n=int(input(print("inserire in numero di casi    n=")))
for i in range(n):
    v0=float(input(print("inserire la velocità iniziale    v0=")))
    t=linspace(0,2*v0/g,20)
    def f1(t):
        return v0*t-g/2*t**2



    y1 = f1(t)
    y2=np.array(y1)
    print(y2)
   
   
    plt.plot(t,y1,"r-")
    plt.axis([0,2*v0/g,0,max(y2)+1])
   
    plt.xlabel("sec")
    plt.ylabel("metri")
    plt.show()





