                                     # -*- coding: utf-8 -*-
"""
Created on Thu Oct 27 19:22:54 2022
questo script:
    legge ,in due modi diversi, i dati contenuti
    
    nel filename :
    
    1. nella prima lettura si splittano le linee
    
      l'ultima parola : words[-1] contiene il valore numerico
    
      mentra la prima o le prime due contengono la parte
    
      letterale che poi costituisce la KEYS del DICTIONARY
    
    2. nella seconda lettura si contano gli spazi occupati dalla
    
       parte letterale e quelli occupati dalla parte numerica,
       
       ovvero fino al carattere 14 la letterale , dopo il carattere o 
       
       spazio 15 la numerica.
    
@author: Utente
"""

def read_densities(filename):   # NB il filename andrà tra apici
    infile = open(filename, 'r')
    densities = {}
    for line in infile:
        words = line.split()
        density = float(words[-1])

        substance= ' '.join(words[:-1])
        #print(substance)
        densities[substance] = density
    infile.close()
    return densities


def read_densities_2(filename):
    mydict={}
    with open(filename, 'r') as infile:
        for line in infile:
            substance = line[:14].strip()
            density = float(line[15:].strip())
            mydict[substance] = density
        return mydict


if __name__ == '__main__':
    import pprint
    print('funzione def read_densities(filename)   ')
    pprint.pprint(read_densities('densities.dat'))
    print()
    print('funzione def read_densities_2(filename)   ')
    pprint.pprint(read_densities_2('densities.dat'))
    if read_densities('densities.dat') == read_densities_2('densities.dat'):
        print ('The two versions of the function are equivalent.')
    else:
        print ('The two functions are not equivalent!  Fix your stuff, man!')


