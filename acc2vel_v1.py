# -*- coding: utf-8 -*-
"""
Created 13_ Marzo_2024
Ex 5.20 lantangen

Exercise 5.20: Read acceleration data and find velocities
A file src/plot/acc.dat15 contains measurements a0; a1; : : : ;an1 of the acceleration
of an object moving along a straight line. The measurement ak is taken at
time point tk D kt, where t is the time spacing between the measurements. The
purpose of the exercise is to load the acceleration data into a program and compute
the velocity v.t/ of the object at some time t .
In general, the acceleration a.t/ is related to the velocity v(t)=  v0*t+integraleda 0 a t di a(t) dt

 This means that 

If a.t/ is only known at some discrete, equally spaced points in time, a0; : : : ;an1
(which is the case in this exercise), we must compute the integral in (5.22) numerically,
for example by the Trapezoidal rule:

<We assume v0= 0 
il programma ,preliminarmente ,legge i valori contenuti 
nei file acc.dat.dat
utilizza la formula     

@author: Utente
"""
import matplotlib.pyplot as plt
from matplotlib.pyplot import *
from numpy import *
import numpy as np
import sys
t=[]
acc=[]
infile = open('acc.dat', 'r')

#infile.readline() # salta la prima riga
for line in infile:
    words=[float(line) ]
    #print(words)
   
    acc.append((words[0]))
# print(acc)
  

acc=np.array(acc)
#print(acc)

k=len(acc)
#delta_t=float(sys.argv[1])
delta_t=0.2
t=[]
for i in range(len(acc)):
    i=float(i)
    t.append(i*delta_t)
    
t=array(t)
print(len(t))
v=[]
sum=0
for  i in range (1,k):
    sum=sum+acc[i]
    
    
    v.append(sum)

infile.close()
print(len(acc))

for i in range(1,k-1):
    v[i]=(acc[0]+acc[i])/2+v[i]

#plot(t,acc)
#show()
#plot(t,v)
#show()


v.append(v[99])

print(len(v))

plot(v)
xlabel('  t (sec)')
ylabel('V (m/s)')
show()
#
plot(acc)
xlabel('  t (sec)')
ylabel('a (m/s^2)')
#         deltat=float(sys.argv[1])
#            k=int(sys.argv[2])


