def max(l):
    a=len(l)
    n=0
    for i in range(a):
        if(i==0 or l[i]>n):
            n=l[i]
    return(n)
l=[1,2,3,5,8,90,10,99]
mx=max(l)
print(mx)
