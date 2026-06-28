s=0
n=int(input("ENTER"))
while n>0:
    d=n%10
    s=s+d
    n=n//10
print(s)
