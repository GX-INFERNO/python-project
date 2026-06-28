def ins(arr):
    n=len(arr)
    for i in range(n):
        md=i
        for j in range(i+1,n):
            if arr[j]<arr[md]:
                md=j
        arr[i],arr[md]=arr[md],arr[i]
def il():
    arr=[]
    n=int(input("elt"))
    for i in range(n):
        elt=int(input("ENTER"))
        arr.append(elt)
    return arr
arr=il()
print(arr)
ins(arr)
print(arr)
