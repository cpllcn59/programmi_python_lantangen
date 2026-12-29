
"""
Created on Tue Apr 30 16:18:08 2024
Author: Weiyun Lu
Exercise 7.16: Implement a class for numerical differentiation

il programma gira dopo aver corretto la istruzione 26

Se si mutilizza lo script come modulo:
    - si lancia il programma
    - nella console di Spyder si digita X= linspace(a,b,n)
    - table('f(x)',X)
    
    
Verrà stampata una tabella con 4 colonne:
      - i valori della x
      -il calcolo approssimato di f'(x)
      -il calcolo esatto di f'(x)
      -l'errore commesso'
"""

#from numpy import *
from scitools.StringFunction import StringFunction
import sympy
class Central: #numerical differention - centered formula
    def __init__(self, f, h=1E-5):
        self.f = f
        self.h = float(h)
        
    def __call__(self,x):
        f, h = self.f, self.h
        return (f(x+h) - f(x-h)) / (2*h)
        
def table(f, X, h=1E-5): #supply the function as a string
    x = sympy.Symbol('x')
    df_expr = sympy.diff(f)
    df_true = sympy.lambdify([x], df_expr)
    f_func = StringFunction(f)
    df_appr = Central(f_func)
    print ('%18s %18s %18s %18s' %('x', 'df(x) approx', 'df(x) actual', 'error'))
    print ('-'*75)
    for x in X:
        er = abs(df_appr(x)-df_true(x))
        print( '%18.14f %18.14f %18.14f %18.14f' %(x, df_appr(x), df_true(x), er))
        
#This approximate differentiation is exact on quadratics, so we test.
        
def test_Central():
    f = Central(lambda x : x**2 + 3*x - 5)
    x = 5
    ans = 13
   #test_Central()
   #msg = 'The central approximation was not implemented properly.'
    eps = 1E-8
    if abs(f(x) - ans) < eps:
        print("test superato")
    else:
        print("test non superato")
   # assert success, msg
"""
if __name__ == '__main__':
    test_Central()
    
    def f(x):
        return 0.25*x**4
        
    df = Central(f)
    x = 2
    print ('df(%g)=%g' %(x, df(x)))
    print ('exact:', x**3)
 """  
import numpy as np # questa istruzione evita un Warning
X = np.linspace(-np.pi, np.pi, 25)
table('sin(x)*cos(x) + log(x**2)', X)
    