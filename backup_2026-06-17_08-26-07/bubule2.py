def bs(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
def ls():
    arr=[]
    n=int(input("elt"))
    for i in range(n):
        elt=int(input("ENTER"))
        arr.append(elt)
    return arr
arr=ls()
print(arr)
bs(arr)
print(arr)
