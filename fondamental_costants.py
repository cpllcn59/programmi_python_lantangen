# -*- coding: utf-8 -*-
"""
Created on Tue Oct 25 15:24:37 2022
la tabella delle costanti contiene "tre" colonne 
di dati
@author: Utente
"""

infile = open('constants.txt','r')
costant={}
infile.readline()
infile.readline()
for line in infile:
    
    words=line.split()
    print(words)
    if len(words[:-2])==3:
        name=words[0]+ " " + words[1]+ " "+ words[2]
    elif  len(words[:-2])==2:
        name=words[0]+ " " + words[1]
    else :
        name=words[0]
    costant[name]= {words[-2]:words[-1]  }