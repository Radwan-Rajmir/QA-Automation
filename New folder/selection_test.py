A, B, C, D =map(int, input().split(" "))
 
if  ((C>0) and (D>0) and (A%2==0)):
    
    if ((B>C)and(D>A)):
       
        if((C+D)>(A+B)):
            print("Valores aceitos")
        else:
            print("Valores nao aceitos")  
    else:
        print("Valores nao aceitos") 
else:
    print("Valores nao aceitos") 