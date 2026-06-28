def ins(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and key<arr[j]:
            arr[j+1]=arr[j]
            j-=1
            arr[j+1]=key
def ls():
    arr=[]
    n=int(input("N"))
    for i in range(n):
        element=int(input("N"))
        arr.append(element)
    return arr
arr=ls()
print(arr)
ins(arr)
print(arr)
