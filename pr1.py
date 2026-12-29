# -*- coding: utf-8 -*-
"""
Created on Fri Feb  7 15:16:20 2025

@author: Utente
"""
infile = open("data.txt", "r")
numbers = [float(line) for line in infile.readlines()]
infile.close()
mean = sum(numbers)/len(numbers)
print( mean)
print(numbers)