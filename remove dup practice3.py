def red(l):
    x=len(l)
    n=[]
    for a in range(x):
        if l[a] not in n:
            n.append(l[a],)
    return(n)
l=[]
k=int(input("enter how many"))
for i in range(k):
    a=int(input("enter"))
    l.append(a)
print(l)
print(red(l))
