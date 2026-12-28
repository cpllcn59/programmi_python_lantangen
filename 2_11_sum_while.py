"""
The next script is wrong:
    
    
    s=0, k=1, M=100
    while k<M:
        s+=1/k
    print(s)    

when we run it, the work loop.
Type Ctrl+c 
to stop the loop

in EX 2.12 pag 84 we correct the error
There is another way that consists of 
substitute the while loop with for loop 



@author: Utente
"""

s=0;k=1;M=100
while k<M:
    s+=1/k
    k+=1
print(s)
 