# -*- coding: utf-8 -*-
"""
Created on Fri Feb  9 17:57:59 2024

lo script produce una tabella con :
    - prima colonna: temp da 0 a 100 °C di 10 in dieci
    - seconda colonna: i corrispondenti gradi fahrenhneit
    - la terza colonna: trasforma i fahrenheit in gradi  °C 
       con formula approssimata
"""

C_value=-10
C_max=100
print('    C°       F°        CA')
while C_value<C_max:
    
    C_value+=10
    F=1.8*C_value+32
    CA_value=(F-30)/2
    
    print('%5d    % 7.2f   %7.2f' %( C_value,  F , CA_value))
