# -*- coding: utf-8 -*-
"""
Created on Mon Mar 25 16:02:41 2024

@author: Utente
"""

with open('read_pairs2.dat', 'r') as infile:
    text = infile.read()
text = text.replace(')','),')
text = '['+ text + ']'
pairs = eval(text)
import pprint
pprint.pprint (pairs)
