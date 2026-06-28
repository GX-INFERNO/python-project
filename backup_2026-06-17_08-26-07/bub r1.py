def bub(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
def inp():
    arr=[]
    n=int(input("enter"))
    for i in range(n):
        e=int(input("ELT"))
        arr.append(e)
    return arr
arr=inp()
print(arr)
bub(arr)
print(arr)
    
    
