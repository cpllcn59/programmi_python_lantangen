# -*- coding: utf-8 -*-
"""
Created on Fri Oct 21 15:39:40 2022

@author: Utente
"""

with open('read_pairs1.dat', 'r') as infile:
    lines = infile.readlines()

# Analyze the contents of each line
pairs = []   # list of (n1, n2) pairs of numbers
for line in lines:
    words = line.split()
    for word in words:
        word = word[1:-1]  # strip off two parenthesis the first and last 
        n1, n2 = word.split(',')  # strip off the commas
        print(n1,n2)
        n1 = float(n1);  n2 = float(n2)
        pair = (n1, n2)
        pairs.append(pair)  # add 2-tuple to last row
        #print(pairs)
import pprint 
pprint.pprint(pairs)