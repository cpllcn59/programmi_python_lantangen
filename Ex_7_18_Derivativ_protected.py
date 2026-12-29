""" Ex 7.18/477 Lantangen


1. viene costruita la classe Der_pro() dove possiamo:
    leggere h usando get_precision
    modificare h usando set_precision

2. si costruisce la funzione table che stampa una tabella noti:
      - f
      - x
      - hlist
      - dfdx
    In pratica si calcola l'errore al variare di h per x fissato  

"""



class Der_pro():
    def __init__(self, f, h=1E-5):
        self._f = f
        self._h = float(h)
    def __call__(self, x):
        f, h = self._f, self._h # make short forms
        return (f(x+h) - f(x-h))/(2*h)
    def get_precision(self):
        return self._h
    
    def set_precision(self, h):

       
        self._h = h


def table(f, x, hlist, dfdx):
    d = Der_pro(f)
    print ('=' * 57)
    print ('%-14s %-14s %-15s %-15s' \
        % ('x=%g' % x, "f' (exact)", "f' (approx.)", 'Error'))
    print ('-' * 57)
    for h in hlist:
        d.set_precision(h)
        print ('h = %-8.2E | %11.6E   %11.6E   %11.6E' \
            % (h, dfdx(x), d(x), dfdx(x) - d(x)))
    print ('=' * 57 + '\n')

from math import log
hlist = [2 ** (-k) for k in range(1, 49, 4)]
table(log, 1, hlist, lambda x: 1. / x)
    
        
