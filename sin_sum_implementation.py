
"""

Lo sviluppo in serie di sin(x) è dato da:


    sin(x) ~   x - x^3/3! + x^5/5! - x^7/7! + ...
    
    
può essere approssimato interrompendo lo sviluppo ad un valore 

stabilito della potenza
    
    
 """

x = 1.2 # assign some value
N =25 # maximum power in sum
k =1
s = x
tilde=(126)

sign = 1.0
import math
while k < N:
    sign =-sign
    k = k +2
    term = sign*x**k/math.factorial(k)
    s = s + term
print ('sin(%g) = %g approximation with %d terms' %(x, s, N))
print(tilde)