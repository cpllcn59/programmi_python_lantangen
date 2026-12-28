# -*- coding: utf-8 -*-
"""
Created on Sun Aug 28 16:36:42 2022

lo script calcola il valore della 
funzione gaussiana 
Gaussiana valutata :
    - nel punto x=1
    - con valor medio m=0
    - deviazione standard s=2
@author: Utente
"""

from math import *
x=1
m=0
s=2
valore=1/(sqrt(2*pi)*s)*exp(-((x-m)/s)**2/2)
print('nel punto x=1 con m=0, s=2, il valore della gaussiana e ', valore)
