# -*- coding: utf-8 -*-
"""
Created on Sat Oct  1 15:51:07 2022

@author: Utente
"""

import sys
v0=eval(sys.argv[1])
v0=v0/3.6
mi=eval(sys.argv[2])
g=9.81
d=v0**2/(2*g*mi)
print ("distanza arresto %2.1f" %d)