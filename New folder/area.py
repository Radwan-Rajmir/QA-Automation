A, B, C = list(map(float,input().split(" ")))
pi = 3.14159
RTA = (.5*A*C)
CA = (pi*C*C)
TA =(.5*(A+B)*C)
SA =(B*B)
RA =(A*B)

print("TRIANGULO: %.3f"%RTA)
print("CIRCULO: %.3f"%CA)
print("TRAPEZIO: %.3f"%TA)
print("QUADRADO: %.3f"%SA)
print("RETANGULO: %.3f"%RA)