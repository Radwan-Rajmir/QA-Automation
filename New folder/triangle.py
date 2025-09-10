import math
a, b, c= map(float, input().split())

if (a+b<=c) or (a+c<=b) or (b+c<=a):
    t= .5*(a+b)*c
    print("Area = %.1f"%t)
else:
    s=(a+b+c)
    
    print("Perimetro = %.1f" %s)
