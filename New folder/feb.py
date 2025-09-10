n1=0
n2=1
N=int(input())
print(n1, end=" ")
print(n2, end=" ")

for i in range(2,N):
    n3=n1+n2
    print(n3, end=" ")
    n1=n2
    n2=n3

