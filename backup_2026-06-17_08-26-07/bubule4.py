def bubble(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
def ls():
    arr=[]
    n=int(input("N"))
    for i in range(n):
        element=int(input("N"))
        arr.append(element)
    return arr
arr=ls()
print(arr)
bubble(arr)
print(arr)
                    
