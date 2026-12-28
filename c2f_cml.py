"""
questo Script viene eseguito 

direttamente dalla comand_line ovvero:
    
    andare nel Fold contenente il listato 
    (ad esempio C:/Users/Utente/Documents/P_S/CAP 2>)
    scrivere il nome del programma seguito -in questo caso- 
    da un valore numerico
    c2f_cml.py   5
    il programma inserisce tale valore nella 9*C/5+32 
    
    e stampa il risultato  41.0
    
"""

import sys
C=float(sys.argv[1])
F=9.0*C/5+32
print(F)