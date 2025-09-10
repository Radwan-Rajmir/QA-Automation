list1=["1","2","3"]
list2=["a","b","c"]
list3=["1","a","2","b"]

print(list1)
print(list2)
print(list3)

list3.append("a")
print(list3)

list1.clear()
print(list1)

x= list3.copy()
print(x)

y=x.count("a")
print(y)


list3.extend(list2)
print(list3)

index= list3.index("c")
print(index)

list3.insert(4,"z")
print(list3)
  
list3.pop(2)
print(list3)

list3.remove("z")
print(list3)

list3.reverse()
print(list3)

list3.sort()
print(list3)\

print(len(list3))

print(list3[5])

print(list3[-7])

print(list3[2:6])

print(list3[2:])

print(list3[:5])

print(list3[-6:-2])


if "1" in list3:
    print("yes")

mylist = ['apple', 'banana', 'cherry', 'orange', 'kiwi']
print(mylist[1:4])


fruits = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(fruits[2:5])


list4=["aa","bb","cc", "dd"]

list4[2]=["zz"] 
print(list4)

list4[1:3]= ["jj", "kk" ,"ll", "jj"]
print(list4)


list4[1:5]= ['abir']
print(list4)

list4.insert(1,"ii")
print(list4)

#list4.remove("abir")
#print(list4)

list4.pop(1)
print(list4)

#del list4
#print(list4)

#list4.clear()
#print(list4)

for r in list4:
    print(r)

for i in range(len(list4)):
    print(list4[i])

i=0

while i< len(list4):
    print(list4[i])
    i=i+1



print("Hello World")


A=input()
B=input()
X=A+B
print(X)