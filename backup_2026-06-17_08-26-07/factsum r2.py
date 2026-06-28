def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
def sum(n):
    if n==0 :
        return 0
    else:
        return n+sum(n-1)
c=int(input("CHOICE"))
n=int(input("ENTER"))
if c==1:
    print(fact(n))
elif c==2:
    print(sum(n))
else:
    print("INVALID")
            

