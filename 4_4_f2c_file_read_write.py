
"""
in questo script:
    1. si leggono i dati contenuti nel file ball.dat
    2.si trasformano in una unica lista ordinata f_t=sorted(f_t)
    3. si trasformano  gli elementi in float
    4.si grafica 
    5. si stampa tabella ordinata x,t


"""

import itertools

import matplotlib.pyplot as plt





infile = open('ball.dat', 'r')
v0=((infile.readline()).split())[1]
print(type(v0))
infile.readline() 
time=[]
for line in infile:
    numbers=[float(n) for n in infile.readline()] 
    time.append(numbers)  
print(numbers)

f_t=list((itertools.chain.from_iterable(time)))
f_t=sorted(f_t)
infile.close()
#print(flat_time)
v0=float(v0)
x=[]
for t in f_t:
    t=float(t)
    x.append(v0*t-0.5*9.81*t**2)
#print(x)
plt.plot(f_t,x)
plt.xlabel('t')
plt.show()
#print(f_t) 
#print (x)  
print( '   t    x')
for t in f_t:
    t=float(t)
    x=v0*t-0.5*9.81*t**2
    print('% 4.2f %5.2f' %(t,x))

       
    
