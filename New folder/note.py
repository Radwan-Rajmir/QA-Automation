note = int(input())

print(note)

print("%d nota(s) de R$ 100,00"%(note/100))
a = note%100

print("%d nota(s) de R$ 50,00"%(a/50))
a = a%50

print("%d nota(s) de R$ 20,00"%(a/20))
a = a%20

print("%d nota(s) de R$ 10,00"%(a/10))
a = a%10

print("%d nota(s) de R$ 5,00"%(a/5))
a = a%5

print("%d nota(s) de R$ 2,00"%(a/2))
a = a%2

print("%d nota(s) de R$ 1,00"%(a/1))
