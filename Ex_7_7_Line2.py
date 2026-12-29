# -*- coding: utf-8 -*-
"""
Created on Wed Nov 23 11:03:26 2022
- si lancia il programma
- si inseriscono due punti p0, p1 o punto e pendenza o
  pendenza ed intersezione asse x
 >>> p0=(x1,y1)
 >>> p1=numero
  oppure 
  p1=(x1,y1)
  p1=(x2,y2)
  oppure
  p0=numero
  p1=numero
  
  
>>> a=Line(p0,p1)
>>> a.value(x=valore di x) al variare di x si ottengono 
  i valori y della retta
>>> print(a) stampa la equazione della retta
NOTE
1.) isinstance confronta verifica se la prima variabile appartiene al 
                                secondo elenco in caso affermativo è TRUE 
                                altrimenti è FALSE
      
2.) nel metodo __str__ si è inserito replace per rendere visivamente 
    più leggibile la formula della retta

"""

class Line:
    def __init__(self,p0,p1):
        self.p0=p0
        self.p1=p1
        if isinstance(p0,(tuple,list)) and isinstance(p1,(float,int)):
            self.m=p1
            self.q=p0[1]-p1*p0[0]
        elif isinstance(p0,(tuple,list)) and isinstance(p1,(tuple,list)):
             self.m=(self.p1[1]-self.p0[1])/(self.p1[0]-self.p0[0])
             self.q=p0[1]
        else :
            self.m=p0
            self.q=-p0*p1
    print('inserire coppia di punti  p0=(x0,y0)  p1=(x1,y1) ') 
    print()
    print('         oppure')
    print()
    print('inserire prima punto, poi  pendenza  -in questo ordine- \n         p0=(x0,y0)   p1=m')
    print()
    print('         oppure')
    print()
    print('inserire prima pendenza , poi intersezione asse x  \n in questo ordine: p0=m  p1=x0')
         
    def value(self,x):
        return(self.m*x+self.q)
    def __str__(self):
        
        a="y= %d*x + %d;"%(self.m, self.q)
        a = a.replace("+ -", "- ")
        a=a.replace("1*"," ")
        a=a.replace("0*x","")
        return a
    
       
         
 
def test_Line():
    p0=(0,0) 
    p1=(1,1)
    x=4
    y=4
    from Line import Line
    a=Line(p0,p1)
    if abs(a.value(4)-4)<1E-5:
        print('verifica corretta')
    else:
        print('errore')
        print(a.value(4))