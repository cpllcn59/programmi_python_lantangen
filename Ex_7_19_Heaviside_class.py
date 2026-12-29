# -*- coding: utf-8 -*-
"""
Created on Sat Feb 19 18:26:25 2022

@author: Utente
"""
import numpy as np
class Heaviside():
    
    
    def __init__(self, eps=None):
        self.eps = eps
    
    def __call__(self, x):
        eps = self.eps
        
        if eps:
            from numpy import sin, pi
            y = 0
            y = np.where((-eps <= x) & (x < eps), (1 + x/eps + sin(pi * x / eps)/pi) / 2, y)
            y = np.where(x >= eps, 1, y)
        else:
            y = 1 * (x >= 0)
        
        return y

    def plot(self, xmin, xmax):
        import matplotlib.pyplot as plt
        
        plt.figure()
        x = np.linspace(xmin, xmax, 200)
        plt.plot(x, self(x))
        plt.show()