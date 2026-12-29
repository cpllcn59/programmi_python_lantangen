# -*- coding: utf-8 -*-
"""
Created on Mon Mar 18 11:12:59 2024

@author: Utente
"""

def read_densities():
    A=['a','b','c']
    B=[1,2,3]

    densities = {}
    for i in range(3):
        density = B[i]
        substance = A[i]
        

        densities[substance] = density
    
    return densities

densities = read_densities()

print(densities)
print(list(densities.values())[0])