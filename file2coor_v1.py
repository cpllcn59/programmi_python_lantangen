# -*- coding: utf-8 -*-
"""
Created on Mon Mar 25 09:46:01 2024

@author: Utente
"""

infile = open('xyz.txt', 'r')
coor = []  # list of (x,y,z) tuples
for line in infile:
    #print(line)
    x_start = 2
    y_start = 12
    z_start = 24
    x = line[x_start+2:y_start]
    y = line[y_start+2:z_start]
    z = line[z_start+2:]
    print ('debug: x="%s", y="%s", z="%s"' % (x,y,z))
    coor.append((float(x), float(y), float(z)))
infile.close()

import numpy as np
coor = np.array(coor)
print()
print( coor.shape)
print( coor)
