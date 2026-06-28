def sst(arr):
    n=len(arr)
    for i in range(n):
        m=i
        for j in range(i+1,n):
            if arr[j]<arr[m]:
                m=j
        arr[i],arr[m]=arr[m],arr[i]





def inp():
    arr=[]
    n=int(input("enter"))
    for i in range(n):
        e=int(input("elt"))
        arr.append(e)
    return arr
arr=inp()
print(arr)
sst(arr)
print(arr)
