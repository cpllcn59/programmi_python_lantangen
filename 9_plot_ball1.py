# -*- coding: utf-8 -*-
"""
Created on Sat Oct  8 16:09:40 2022
Ex 5.9
@author: Utente
"""
#import numpy as np
from numpy import *
#import matplotlib.pyplot  as plt
from matplotlib.pyplot import *
v0=10
g=9.81
t=linspace(0,2*v0/g,20)
y=v0*t-g*t**2/2
plot(t,y)
xlabel('t (sec)')
ylabel('h (meter)')
title(' object motion under gravity')