# -*- coding: utf-8 -*-
"""
Created on Mon Mar 18 15:43:57 2024

@author: Utente
"""

infile = open('table.dat', 'r')
lines = infile.readlines()              #legge tutte le righe
infile.close()
data = {}        #  data[property][measurement_no] = propertyvalue
first_line = lines[0]

properties = first_line.split()
print(properties)
for p in properties:
    data[p]={} 
    #data[p] = {}
for line in lines[1:]:
    words = line.split()
      
    i = int(words[0])       # measurement number
    values = words[1:]      # values of properties
    for p, v in zip(properties, values):
        if v != 'no':
            data[p][i] = float(v)
            

# Compute mean values
for p in data:
    values = data[p].values()
   # print(data[p].values())
    data[p]['mean'] = sum(values)/len(values)
    media=sum(values)/len(values)
for p in sorted(data):
    print ('Mean value of property %s = %g' % (p, data[p]['mean']))
    #print ('Mean value of property %s = %g' % (p, media))
#import scitools.pprint2
#scitools.pprint2.pprint(data)
#print(data)
