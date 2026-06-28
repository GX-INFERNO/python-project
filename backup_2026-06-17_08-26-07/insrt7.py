def slr(arr):
    n=len(arr)
    for i in range(n):
        md=i
        for j in range(i+1,n):
            if arr[j]<arr[md]:
                md=j
        arr[i],arr[md]=arr[md],arr[i]
                
                
def ls():
    arr=[]
    n=int(input("N"))
    for i in range(n):
        element=int(input("N"))
        arr.append(element)
    return arr
arr=ls()
print(arr)
slr(arr)
print(arr)
                
