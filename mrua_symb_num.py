# -*- coding: utf-8 -*-
"""
Created on Mon May  4 11:03:30 2026

@author: Utente
"""
""" questo script:
    - partendo dalla legge oraria y=y(t) ,
    ricava per via simbolica
    velocità v(t)
    accelerazione a(t)
    - successivamente ,attraverso la funzione LAMBDIFY, 
    calcola i valori numerici di posizione , velocità, accelerazione,
    previo inserimento di t, v0, g 
    tali valori sono poi stampati su schermo
    """
from sympy import *
t,v0,g=symbols('t v0 g')
y=v0*t-(1/2)*g*t**2
print('y=',y)
dydt=diff(y,t)
print('v=',dydt)
a=diff(y,t,t)
print('a=',a)
pos=lambdify([t,v0,g],y)

v=lambdify([t,v0,g],dydt)

a=lambdify([t,v0,g],a)



t=(float(input("inserire t....t=")))
print()
v0=(float(input("inserire v0....v0=")))
print()
g=(float(input("inserire g....g=")))
print()

print('y=',pos(t,v0,g))


print('v=',v(t,v0,g))


print('a=',a(t,v0,g))



