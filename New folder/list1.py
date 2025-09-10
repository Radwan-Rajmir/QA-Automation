list1= ["white", "Black", "Red"]
print(list1)

ti= ["a", "b", "c"]
rrr=["1", "2"]
print(ti)
print(len(ti))
print(type(rrr))

le= list(("a","b","c", "a"))
print(rrr)
ti.clear()
print(ti)
rrr.append("a")
print(rrr)
b= rrr.copy()
print(b)
g=le.count("a")
print(g)

list1.extend(rrr)
print(list1)
x= list1.index("a")
print(x)

list1.insert(2,"s")
print(list1)

list1.pop(2)
print(list1)

list1.reverse()
print(list1)
list1.sort()
print(list1)
