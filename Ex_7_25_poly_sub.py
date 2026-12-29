# -*- coding: utf-8 -*-
"""
Indicazioni:
    
quando si definisce un polinomio si procede così:
  >>>  p1=Polynomial([1,2,2,3])
    
  >>>  p2=Polynomial([1,-2,1])
    
possiamo stamparli con >>> print(p1)

possiamo sommarli >>> p3=p1+p2

possiamo valutarli numericamente :
   >>> p1(2) valuta il polinomio, p1 per x=2    
     
"""

class Polynomial:
    def __init__(self, coefficients):
        self.coeff = coefficients
        
    def __call__(self, x):
        """Evaluate the polynomial.""" 
        s = 0 
        for i, c in enumerate(self.coeff):
            s += c*x**i
        return s
    
    def __sub__(self, other):
        """Return self + other as Polynomial object.""" 
        
        # Start with the longest list and add in the other
        if len(self.coeff) > len(other.coeff):
            result_coeff = self.coeff[:]  # copy!
            for i in range(len(other.coeff)):
                result_coeff[i] -= other.coeff[i]
        else:
            result_coeff = other.coeff[:] # copy!
            for i in range(len(self.coeff)):
                result_coeff[i] -= self.coeff[i]
        
        return Polynomial(result_coeff)
    
    def __str__(self):
        terms = []

        for i, c in enumerate(self.coeff):

        # Salta i termini con coefficiente zero
            if c == 0:
                continue

        # Termine costante
        if i == 0:
            term = '%g' % abs(c)

        # Termine di primo grado
        elif i == 1:
            if abs(c) == 1:
                term = 'x'
            else:
                term = '%g*x' % abs(c)

        # Termini di grado superiore
        else:
            if abs(c) == 1:
                term = 'x^%d' % i
            else:
                term = '%g*x^%d' % (abs(c), i)

        # Primo termine
        if not terms:
            if c < 0:
                terms.append('-' + term)
            else:
                terms.append(term)

        # Termini successivi
        else:
            if c < 0:
                terms.append('- ' + term)
            else:
                terms.append('+ ' + term)

    # Se tutti i coefficienti sono zero
        if not terms:
            return '0'

        return ' '.join(terms)    
    
    """
    def __str__(self):
        s = ''
        for i in range(0, len(self.coeff)):
          
                s += ' + %g*x^%d' % (self.coeff[i], i)
        # Fix layout
        
        s = s.replace('+ -', '- ')
        
      
        if 'x^0'!='1':
            s=s.replace('*x^0',' ')
        else:
            s = s.replace(' *1','')
        s = s.replace('x^1 ', 'x ')
     
        s = s.replace('1*', '') # will replace x^100 by x^00
        s = s.replace(' + 0*x', '') # will replace x^100 by x^00
        s = s.replace('0*x^2', ' ')
        s = s.replace('0 + ', '')
       
        if s[0:3] == ' + ':  # remove initial +
            s = s[3:]
          
        if s[0:3] == ' - ':  # fix spaces for initial -
            s = '-' + s[3:]
           
        return s
   
    
   
    
   
    
   
 """   
   
    
   
    
   
    
   
    
   
    
   
    
   
    
   
    
   
    
   
    
   
    
   
        
        
        
        
        
        
        
        
        
        
        
        