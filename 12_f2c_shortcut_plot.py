# -*- coding: utf-8 -*-
"""
Created on Sun Mar 10 15:33:36 2024

@author: Utente
"""


from numpy import *

from matplotlib.pyplot import *
import sys
g=9.81
#n=int(sys.argv[1])
#figure()
F=linspace(-20,120,50)
C1=(F-30)/2
C2=(F-32)*5/9
    
    
    
plot(F,C1,'r-.',F,C2,'bx')
xlabel(' Fahrenheit degrees')
ylabel(' Celsius degrees')
legend([ 'approximated','exacted'])
show()



