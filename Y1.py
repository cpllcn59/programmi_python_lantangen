"""
Created on Fri Apr  5 16:41:34 2024

vengono fornite le indicazioni sulla classY

"""

class Y:
    
    """ 
    Mathematical function for the vertical motion of a ball
    
    Methods:
        constructor (v0): set initial velocity v0
        value(t): compute the height as function of t.
        formula(): print out the formula for the height
        
        
    Data attributes:
        v0: initial velocity of the ball (time 0)
        g:  acceleration of gravity (fixed)
        
    Usage:
        >>> y=Y(3)
        >>> position1=y.value(0.1)
        >>> position2=y.value(0.3)
        >>> print(y.formula())
           v0+t-0.5*g*t**2
       
    """
    
    def __init__(self,v0):
        self.v0=v0
        self.g=9.81
    def __call__(self,t):
        return self.v0*t-0.5*self.g*t**2
        
            
   # def value(self,t):
        #return self.v0*t-0.5*self.g*t**2

    def formula(self):
            return" v0*t-0.5*g*t**2; v0=%g" % self.v0
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            
            