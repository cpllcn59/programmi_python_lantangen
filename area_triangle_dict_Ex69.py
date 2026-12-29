""" questo scripts calcola l'area di un triagolo noti i vertici

inoltre contiene un test di verifica area.

1. Eseguendo il programma vengono richieste le coordinate di tre punti
2. digitando sulla console di Spyder triangle_area(T) si ottiene il valore dell'area'
    
    triangle_area(T)  per il calcolo area
    
  Se si inseriscono le coordinate (0,0),  (1,0),  (0,2) si
  può procedere digitando
  
    test_triangle_area()     per eseguire il test di confronto
                             tra area calcolata ed area esatta 
"""       
# inserimento dei punti
v1x=float(input(print('inserire il valore v1x')))
v1y=float(input(print('inserire il valore v1y')))
v2x=float(input(print('inserire il valore v2x')))
v2y=float(input(print('inserire il valore v2y')))
v3x=float(input(print('inserire il valore v3x')))
v3y=float(input(print('inserire il valore v3y')))
v1=(v1x,v1y)
v2=(v2x,v2y)
v3=(v3x,v3y)
T= {1:v1,2:v2,3:v3}

def triangle_area(T):
    return (T[1][0]*T[2][1]+T[2][0]*T[3][1]+T[3][0]*T[1][1]-(T[1][1]*T[2][0]+T[2][1]*T[3][0]+T[3][1]*T[1][0]))/2



def test_triangle_area():
    """    
    Verify the area of a triangle with vertex coordinates
    (0,0), (1,0), and (0,2).
    """ 
  
    expected = 1
    computed = triangle_area(T)
    tol = 1E-14
    if (expected - computed) < tol:
        print ("test ok")
        print  ("computed area=%g           expected  area=  %g" % (computed, expected))
    else:
        print ("test no ok")
