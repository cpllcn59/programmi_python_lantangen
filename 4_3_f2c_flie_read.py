# -*- coding: utf-8 -*-
"""
Created on Fri Sep 30 11:34:22 2022

il programma Ex 4.3 pag 216 di Lantangen
legge la temperatura su un file 
del tipo  txt di nome temp.txt


Temperatura data              # riga 1
                              # riga 2
----------------              # riga 3
Fahrenheit degrees: 67.2     # riga 4


il programma salta le prime tre righe
splitta la 4 riga in parole e legge la terza parola

  
la temperatutra in gradi fahrenheit
in uscita- 


Exercise 4.3: Read a number from file
Author: Weiyun Lu
"""

infile = open('temp.txt', 'r')
infile.readline() # salta la prima riga
infile.readline() # salta la seconda riga
infile.readline() # salta la terza riga
F = float(((infile.readline()).split())[2])
infile.close()
C = (5.0/9) * (F - 32)
print (C)












