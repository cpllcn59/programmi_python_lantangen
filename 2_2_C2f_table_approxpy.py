# -*- coding: utf-8 -*-
"""
Created on Fri Feb  9 17:57:59 2024

@author: Utente
"""

C_value=-10
C_max=100
print('    C°       F°     C°_Aprox ')
while C_value<C_max:
    
    C_value+=10
    F=1.8*C_value+32
    CA_value=(F-30)/2
    
    print('%5d    % 7.2f   %7.2f' %( C_value,  F , CA_value))
