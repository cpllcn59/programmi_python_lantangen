# -*- coding: utf-8 -*-
"""
Created on Mon Oct 24 16:03:17 2022

@author: Utente
"""

infile = open("budget.csv", "r") # CSV file
import csv
table =[]
for row in csv.reader(infile):
    table.append(row)
infile.close()
for r in range(1,len(table)):
    for c in range(1,len(table[0])):
        table[r][c]=float(table[r][c])
row=[0.0]*len(table[0])
row[0]='sum'
for c in range(1,len(row)):
    s=0
    for r in range(1,len(table)):
        s+=table[r][c]
    row[c]=s    
table.append(row)
outfile= open("budget2.csv","w")
writer=csv.writer(outfile)
for  row in table:
    writer.writerow((row))
    '\n'
outfile.close()    
