X= float(input())
print("NOTAS:")
print("%d nota(s) de R$ 100.00" %(X/100))
X= X%100
print("%d nota(s) de R$ 50.00" %(X/50))
X= X%50
print("%d nota(s) de R$ 20.00" %(X/20))
X= X%20
print("%d nota(s) de R$ 10.00" %(X/10))
X= X%10
print("%d nota(s) de R$ 5.00" %(X/5))
X= X%5
print("%d nota(s) de R$ 2.00" %(X/2))
X= X%2

print("MOEDAS:")

print("%d moeda(s) de R$ 1.00" %(X/1))
X= X%1
m=X*100
print("%d moeda(s) de R$ 0.50" %(m/50))
m= m%50
print("%d moeda(s) de R$ 0.25" %(m/25))
m= m%25
print("%d moeda(s) de R$ 0.10" %(m/10))
m= m%10
print("%d moeda(s) de R$ 0.05" %(m/5))
m= m%5
print("%d moeda(s) de R$ 0.01" %(m/1))
