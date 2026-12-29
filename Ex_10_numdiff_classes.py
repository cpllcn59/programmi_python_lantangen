    
    
from math import sin, cos


class Diff(object):
    def __init__(self, f, h=1E-5):
        self.f = f
        self.h = float(h)


class Central(Diff):
    # numerical differentiation - centered formula
    def __call__(self, x):
        f, h = self.f, self.h
        return (f(x+h) - f(x-h)) / (2*h)


class Backward1(Diff):
    def __call__(self, x):
        f, h = self.f, self.h
        return (f(x) - f(x-h)) / h


class Derivative(Diff):
    def __call__(self, x):
        f, h = self.f, self.h
        return (f(x+h) - f(x)) / h


# Funzione
f = sin

# Punto in cui calcolare la derivata
x = 1.0

# Derivata esatta
exact = cos(x)

# Creo i tre metodi numerici
central = Central(f)
backward = Backward1(f)
forward = Derivative(f)

# Calcolo le derivate
d_central = central(x)
d_backward = backward(x)
d_forward = forward(x)

print("x =", x)
print()
print("Derivata esatta:       ", exact)
print("Derivata centrale:     ", d_central)
print("Derivata backward:     ", d_backward)
print("Derivata forward:      ", d_forward)

print()
print("Errore centrale:       ", abs(d_central - exact))
print("Errore backward:       ", abs(d_backward - exact))
print("Errore forward:        ", abs(d_forward - exact))