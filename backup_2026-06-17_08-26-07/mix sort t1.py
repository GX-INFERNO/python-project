def bub(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
def sst(arr):
    n=len(arr)
    for i in range(n):
        m=i
        for j in range(i+1,n):
            if arr[j]<arr[m]:
                m=j
        arr[i],arr[m]=arr[m],arr[i]
def ins(arr):
    for i in range(len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key

def inp():
    arr=[]
    n=int(input("enter"))
    for i in range(n):
        e=int(input("elt"))
        arr.append(e)
    return arr

arr=inp()

print(arr)
c=int(input("choice"))
if c==1:
    bub(arr)
    print(arr)
elif c==2:
    sst(arr)
    print(arr)
else:
    ins(arr)
    print(arr)
