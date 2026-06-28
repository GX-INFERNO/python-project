def binary(arr,tg):
    n=len(arr)
    l,h=0,n-1
    for i in range(n):
        m=(h+l)//2
        if tg==arr[m]:
            return m
        elif tg>arr[m]:
            l=m+1
        else:
            h=m-1
def ls():
    arr=[]
    n=int(input("N"))
    for i in range(n):
        element=int(input("N"))
        arr.append(element)
    return arr
arr=ls()
tg=int(input("tg"))
r=binary(arr,tg)
if r!=-1:
    print(r)
else:
    print("NO")
