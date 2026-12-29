# -*- coding: utf-8 -*-
"""
Created on Thu Mar 28 12:22:47 2024

@author: Utente
"""

def load(studentfile):
    infile = open(studentfile, 'r')
    data = {}
    for line in infile:
        i = line.find('Name:')
        if i != -1:
# line contains ’Name:’, extract the name.
...
        elif line.isspace(): # Blank line?
            continue # Yes, go to next loop iteration.
        else:
# This must be a course line, interpret the line.
...
infile.close()
return data