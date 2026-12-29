# -*- coding: utf-8 -*-
"""
Created on Fri Oct 28 17:27:51 2022

@author: Utente
"""
from numpy import *
from matplotlib.pyplot import *
import matplotlib.pyplot as plt
infile = open('lnoutput.txt', 'r')
eps = [] #intialize three empty lists
exa = []
enn = []
for line in infile:
    if line.find('epsilon:') == -1: #if we can't find epsilon, skip this line
        continue
    else: #otherwise, process the line
        words = line.split(',')
        print(words)
        epsilon = float(words[0].split(':')[1].strip())
        print(epsilon)
        exact = float(words[1].split(':')[1].strip())
        n = float(words[2].split('=')[1].strip())
        eps.append(epsilon)
        exa.append(exact)
        enn.append(n)
eps = array(eps)
eps=log(eps) #convert lists to arrays
exa = array(exa)
exa=log(exa)
enn = array(enn)
infile.close()
plt.plot(enn, eps, '-b')
plt.plot( enn, exa, '-r')
plt.xlabel('n')
plt.ylabel('log(exa)/n')
plt.title('Ln sum errors')
plt.legend(['errore epsilon','errore esatto'])