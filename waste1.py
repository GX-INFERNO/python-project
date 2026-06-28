a=[1,2,3,4,5,6,7,8,9]
s=0
n=len(a)
for i in range(n):
   e=a.pop()
   s+=e
print(s)
print(n)
print(s/n)
