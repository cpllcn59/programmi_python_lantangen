# -*- coding: utf-8 -*-
"""
Created on Sun May 31 17:50:23 2026

ESEMPIO

QUESTO SCRIPT CONDIDERA i valori assunti da una funzione in un certo numero di 
punti equidistanziati all'intermo di un intervallo [a,b].

Se questi punti soddisfano la condizione di estremi_locali verranno inseriri in 

liste Pmax o Pmin assieme ai valori che la funzione ivi assume Fmax o Fmin.

Vengono poi definiti un certo numero di metodi:
    
    __init__
    punti
    estremi_locali
    global_max
    global_min
    get_all_maxima
    get_all_minima
    
si lancia il programma
>>>   %runfile 'C:/Users/Utente/Documents/P_S/CAP 7 Classi_Introduzione/minmaxf.py' --wdir

>>>    from math import sin


>>>    m=MinMaxf(sin,0,30,150)


>>>    m.global_max()
           
        xmax=20.20 ymax=1.00
        
        
>>>    m.global_min()

       xmin=11.00    ymin=-1.00
       
       
>>>    m.get_all_minima()

       4.800  -0.996 
       11.000  -1.000 
       17.200  -0.997 
       23.600  -0.999 
       29.800  -0.999 
       
       
>>>   m.get_all_maxima()

      1.600   1.000 
      7.800   0.999 
      14.200   0.998 
      20.400   1.000 
      26.800   0.995       


 
 

"""
from math import *
class MinMaxf:
    def __init__(self,f,a,b,n):
        self.f=f
        self.a=a
        self.b=b
        self.n=n
        
    def punti(self):
        h=(self.b-self.a)/self.n
        e=[self.a+i*h for i in range(self.n+1)]
        return(e)
    def estremi_locali(self):
        e=self.punti()
        y=[ self.f(xi)  for xi in e]
        Pmax=[]
        Pmin=[]
        Fmax=[]
        Fmin=[]
      
        for i in range(1,len(e)-1):
            if  y[i]>y[i-1] and y[i]>y[i+1]:
                    Pmax.append(e[i])
                    Fmax.append(y[i])
                   
            elif  y[i]<y[i-1] and y[i]<y[i+1]:
                     Pmin.append(e[i])
                     Fmin.append(y[i]) 
        #print("Pmax=",Pmax)
        #print("Fmax=",Fmax)
        #print(Pmax)
        return Pmax, Fmax,Pmin,Fmin
 
    # Controllo che l'indice sia valido
    def global_max(self):
        Pmax, Fmax, Pmin, Fmin = self.estremi_locali()

        if not Fmax:
            print("Nessun massimo locale trovato")
            return

        imax = Fmax.index(max(Fmax))

        xmax = Pmax[imax]
        ymax = Fmax[imax]

        print("xmax = %3.2f   ymax = %3.2f" % (xmax, ymax))
           
    def global_min(self):
         Pmax, Fmax, Pmin, Fmin = self.estremi_locali()

         if not Fmin:
             print("Nessun massimo locale trovato")
             return

         imin = Fmin.index(min(Fmin))

         xmin = Pmin[imin]
         ymin = Fmin[imin]

         print("xmin = %3.2f   ymin = %3.2f" % (xmin, ymin))   
        
               
    def get_all_maxima(self):
        Pmax, Fmax, Pmin, Fmin = self.estremi_locali()
       
        coppie=[]

        for i in range(len(Pmax)):
            print(" % 5.3f  % 5.3f " % (Pmax[i],Fmax[i]))
            
         
       
    
    def get_all_minima(self):
          Pmax, Fmax, Pmin, Fmin = self.estremi_locali()
         
          coppie=[]

          for i in range(len(Pmin)):
              print(" % 5.3f  % 5.3f " % (Pmin[i],Fmin[i]))
        
        
        
        
        