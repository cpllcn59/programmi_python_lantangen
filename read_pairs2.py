# -*- coding: utf-8 -*-
"""
Created on Sun Mar 24 16:58:09 2024

@author: Utente
"""

# Load the file into list of lines
with open('read_pairs2.dat', 'r') as infile:
    lines = infile.readlines()
    print(lines)
    print()
# Analyze the contents of each line
pairs = []   # list of (n1, n2) pairs of numbers
for line in lines:
    
    line = line.strip()  # 
    print(line.strip())
    print()
    
    line = line.replace(' ', '')  # remove all blanks
    print (line)
    print()
    words = line.split(')(')
    #print(words)
    #print()
    # strip off leading/trailing parenthesis in first/last word:
    words[0] = words[0][1:]      # (-1,3  ->  -1,3
    words[-1] = words[-1][:-1]   # 8.5,9) ->  8.5,9
    for word in words:
        n1, n2 = word.split(',')
        n1 = float(n1);  n2 = float(n2)
        pair = (n1, n2)
        pairs.append(pair)
print()
import pprint
pprint.pprint(pairs)
