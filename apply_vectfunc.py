# -*- coding: utf-8 -*-
"""

Ex 5.5/ 313  data una lista v:
    - 1. trasformaimo la lista in un vettore
    - 2. applichiamo la funzione vettoriale h(x) usando numpy (no math)
    - 3. successivamente utilizziamo math
    - 4. applichiamo la funzione scalare ai vari elementi della lista
    - 5. confrontiamo i risultati ottenuti
@author: Utente
"""

import numpy as np
from numpy import *
#from math import *
#import matplotlib.pyplot  as plt
from matplotlib.pyplot import *
v=[2,3,-1]
a=array(v)

def h(x): 
    return x**3+x*exp(x)+1
print(h(a))
import math
from math import *
for i in range(3):
    print(h(v[i]))
    if abs(h(v[i])-h(a[i]))< 0.01:
        print ('valori coincidenti')
    else:
        print('valori discordanti')