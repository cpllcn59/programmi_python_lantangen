# -*- coding: utf-8 -*-
"""
Created on Fri Oct  7 12:21:35 2022
vectorized function
N.B. gira con numpy


dopo virgolettato esercizio con vettorializzazione
@author: Utente
"""

#import numpy as np
from numpy import *
#from math import *
#import matplotlib.pyplot  as pl
from matplotlib.pyplot import *

def h(x): 
    return 1/sqrt(2*pi)*exp(-x**2/2)
dx=8/41
xlist=[-4+i*dx for i in range (41)]
ylist=[h(xlist[i]) for i in range (41)]
plot(xlist,ylist)
show()

"""

from numpy import *

from matplotlib.pyplot import *


x=linspace(-4,4,41)
h=e**(-x**2/2)/(sqrt(2*pi))
plot(x,h)

"""