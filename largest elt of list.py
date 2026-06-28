def lnb(l1):
    l=len(l1)
    n=0
    for i in range(l):
        if(i==0 or l1[i]>n):
            n=l1[i]
    return n
l1=[1,2,3,4,5,6,7,8,9]
mn=lnb(l1)
print(l1)
print(" lagest",mn)
