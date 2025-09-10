li = list(map(int, input().split()))
x,y,z=li
Asort= sorted(li)
Dsort= sorted(li, reverse=True)
for i in Asort:
    print(i)
print()
for j in Dsort:
    print(j)
