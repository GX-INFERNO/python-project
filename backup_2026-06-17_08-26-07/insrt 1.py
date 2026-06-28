def ins(arr):
    n=len(arr)
    for i in range(n):
        minindex=i
        for j in range(i+1,n):
            if arr[j]<arr[minindex]:
                minindex=j
        arr[i],arr[minindex]=arr[minindex],arr[i]
def ls():
    arr=[]
    n=int(input("elt"))
    for i in range(n):
        elt=int(input("ENTER"))
        arr.append(elt)
    return arr
arr=ls()
print(arr)
ins(arr)
print(arr)
