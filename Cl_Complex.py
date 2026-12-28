# -*- coding: utf-8 -*-
"""
Created on Mon May 25 16:59:51 2026

@author: Utente
"""
from math import sqrt
class Complex(object):
    def __init__(self, real, imag=0.0):
        self.real = real
        self.imag = imag
    def _illegal(self, op):
         print ('illegal operation "%s" for complex numbers' % op )  
    def __add__(self,other):
        return Complex(self.real +other.real,
                       self.imag +other.imag)
    def __sub__(self,other):
        return Complex(self.real-other.real,
                       self.imag-other.imag)
    def __mul__(self,other):
        return Complex(self.real*other.real-self.imag*other.imag,
                       self.imag*other.real+self.real*other.imag)
    def __div__(self,other):
        sr,si,o_r,oi=self.real,self.imag,
        other.real,other.imag#short forms
        r =float(o_r**2+oi**2)
        return Complex((sr*o_r+si*oi)/r,(si*o_r-sr*oi)/r)
    def __abs__(self):
        return sqrt(self.real**2 +self.imag**2)
    def __neg__(self): #defines-c(cisComplex)
        return Complex(-self.real,-self.imag)
    def __eq__(self,other):
        return self.real==other.realandself.imag ==other.imag
    def __ne__(self,other):
        return not self.__eq__(other)
    def __str__(self):
         return "(%g,%g)" %(self.real,self.imag)
    def __repr__(self):
        return "Complex"+str(self)
    def __pow__(self,power):
        raise NotImplementedError\
            ("self**poweris not yet impl.for Complex")
            
    def __gt__(self, other): self._illegal(">")
    def __ge__(self, other): self._illegal(">=")
    def __lt__(self, other): self._illegal("<")
    def __le__(self, other): self._illegal("<=")        
            
         
a=2+3j
b=2-2j
print(a+b)
print(a-b)
print(a**2)

        