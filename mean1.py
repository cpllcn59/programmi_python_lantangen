# -*- coding: utf-8 -*-
"""
Created on Sat Feb 24 15:49:51 2024
ex pag 165
@author: Utente
"""

infile = open('data.txt', 'r')

lines = []
for line in infile:
    # print (line)
    lines.append(line)
infile.close()
print (lines)

mean = 0
for line in lines:
    number = float(line)
    mean = mean + number
mean = mean/len(lines)
print (mean)