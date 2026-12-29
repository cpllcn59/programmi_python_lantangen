

""" 

EX 7_11/474

Modificare la classe in Ex 1 di modo che risulti

print /f(pi))=0.01335383513703555
f.a=2
f(pi)=0.0005770715401197441
print(f)=exp(-a*x)*sin(w*x)

"""



from math import *
class F2:
    
    def __init__ (self,a,w):
        self.a=a
        self.w=w
    
    def __call__(self,x):
        
        a,w=self.a,self.w
        
        return exp(-a*x)*sin(w*x)
        
     
    def __str__(self):
        return ('exp(-a*x)*sin(w*x)')
from math import pi 
f=F2(1.0,0.1)  # assegno alla classe a=1, w=0.1
print(f(pi))
f.a=2    # assegno alla classe a=2
print(f(pi))
print(f)
