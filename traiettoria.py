# -*- coding: utf-8 -*-
"""
Created on Thu Feb  8 17:58:08 2024

@author: Utente

questo listato calcola la altezza y corrispondente alla ascissa 

x ; nota la velocità iniziale v0, l'angolo di lancio theta, 

si ricava da

 y=y0+v0sin(theta)t-0.5*g*t**2 

  x=v0cos(theta)*t  da cui t=x/(v0*cos(theta))
  
  di ipotizza x0=0
'
"""
g = 9.81    # m/s**2
v0 = 15     # km/h
theta = 60  # degrees
x = 0.5     # m
y0 = 1      # m

print ("""\
v0    = %.1f km/h
theta = %d degrees 
y0    = %.1f m
x     = %.1f m\
""" % (v0, theta, y0, x))
print() 
from math import pi, tan, cos
# Convert v0 to m/s and theta to radians
v0 = v0/3.6
theta = theta*pi/180

y = x*tan(theta) - 1/(2*v0**2)*g*x**2/((cos(theta))**2) + y0

print ('y     = %.1f m' % y)


