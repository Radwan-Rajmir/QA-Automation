a,b,c= list(map(int, input().split(" ")))
miror= ((int(a)+int(b)+abs(int(a)-int(b)))/2)
mx= ((int(miror)+int(c)+abs(int(miror)-int(c)))/2)

print("%d eh o maior"%mx)