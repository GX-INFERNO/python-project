def bub(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
def slr(arr):
    n=len(arr)
    for i in range(n):
        md=i
        for j in range(i+1,n):
            if arr[j]<arr[md]:
                md=j
        arr[i],arr[md]=arr[md],arr[i]
def ins(arr):
    for i in range(len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key
def lnr(arr,tg):
    for index,elt in enumerate(arr):
        if tg==elt:
            return index
    return -1
def binary(arr,tg):
    n=len(arr)
    l,h=0,n-1
    
    for i in range(n):
        m=(l+h)//2
        if tg==arr[m]:
            return m
        elif tg>arr[m]:
            l=m+1
        else:
            h=m-1
    return -2
def ls():
    arr=[]
    n=int(input("n"))
    for i in range(n):
        elt=int(input("e"))
        arr.append(elt)
    return arr
arr=ls()
print(arr)
bub(arr)
print(arr)
slr(arr)
print(arr)
ins(arr)
print(arr)

tg=int(input("tg"))
r=lnr(arr,tg)
if r!=-1:
    print(r)
else:
    print("no")
g=lnr(arr,tg)
if g!=-2:
    print(g)
else:
    print("no")

 
        
        
                
        
