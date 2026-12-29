# -*- coding: utf-8 -*-
"""
Created on Fri Feb 25 11:31:06 2022

@author: Utente

"""

import numpy as np
class PiecewiseConstant():
   
    
    def __init__(self, points, xmax):
        self.points, self.xmax = points, xmax
        
    def __call__(self, x):
        y = np.nan
        for v, xi in self.points:
            y = np.where((xi <= x) & (x < self.xmax), v, y)
        return y
    
    def plot(self):
        import matplotlib.pyplot as plt
        
        plt.figure()
        x = np.linspace(self.points[0][1], self.xmax, 1000)
        plt.plot(x, self(x))
        plt.show()
f = PiecewiseConstant([(0.4, 1), (0.2, 1.5), (0.1, 3)], xmax=4)
print(f(1.5), f(1.75), f(4))
x = np.linspace(-1, 4, 21)
print(f(x))
f.plot()
