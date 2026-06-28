def bs(arr):
    n=len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
def il():
    arr=[]
    
    n=int(input("elt"))
    for i in range(n):
        elt=int(input("enter"))
        arr.append(elt)
    return arr
arr=il()
print("orginal",arr)
arr=bs(arr)
print("sort",arr)
