# -*- coding: utf-8 -*-
"""
Created on Wed Nov 23 11:03:26 2022

@author: Utente
"""

class Line:
    def __init__(self,p0,p1):
        self.p0=p0
        self.p1=p1
        if isinstance(p0,(tuple,list)) and isinstance(p1,(float,int)):
            self.m=p1
            self.q=p0[1]-p1*p1[0]
        elif isinstance(p0,(tuple,list)) and isinstance(p1,(tuple,list)):
             self.m=(self.p1[1]-self.p0[1])/(self.p1[0]-self.p0[0])
             self.q=p0[1]
        else :
            self.m=p0
            self.q=-p0*p1
              
    def value(self,x):
        return(self.m*x+self.q)

def test_Line():
    p0=(0,0) 
    p1=(1,1)
    x=4
    y=4
    from Line import Line
    a=Line(p0,p1)
    if abs(a.value(4)-4)<1E-5:
        print('verifica corretta')
    else:
        print('errore')
        print(a.value(4))