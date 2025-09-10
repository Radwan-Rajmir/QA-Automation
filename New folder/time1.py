N=int(input())
h=N/3600
a=N%3600
m=a/60
s=a%60

print("%d:%d:%d" %(h,m,s))