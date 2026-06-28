def fat(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fat(n-1)
def sum(n):
    if n==0:
        return 0
    else:
        return n+sum(n-1)
n=int(input("e"))
c=int(input("C"))
if c==1:
    print(fat(n))
elif c==2:
    print(sum(n))
else:
    print("INVALID")
