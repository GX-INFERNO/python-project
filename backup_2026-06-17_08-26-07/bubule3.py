def bubble(arr):
    n=len(arr)
    for j in range(n):
        for i in range(n-j-1):
            if arr[i]>arr[i+1]:
                arr[i],arr[i+1]=arr[i+1],arr[i]
def ls():
    arr=[]
    n=int(input("n"))
    for i in range(n):
        element=int(input("elt"))
        arr.append(element)
    return arr
arr=ls()
print(arr)
bubble(arr)
print(arr)
            
            
