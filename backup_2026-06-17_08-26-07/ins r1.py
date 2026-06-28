def ins(arr):
    for i in range(1,len(arr)):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j=j-1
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
ins(arr)
print(arr)
