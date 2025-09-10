import math
a,b,c =map(float, input().split(" "))


if (a==0):
    print("Impossivel calcular")
else:
  d= ((b*b)- (4*a*c))
  if d<0:
    print("Impossivel calcular")
  else:
    X1=(((-b)+ (math.sqrt(d)))/(2*a))
    X2=(((-b)- (math.sqrt(d)))/(2*a))
    print("R1 = %.5f" %X1)
    print("R2 = %.5f" %X2)