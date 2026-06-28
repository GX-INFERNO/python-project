def binary(arr,target):
    low,high=0,len(arr)
    
    while low<=high:
        m=(low+high)//2
        if target==arr[m]:
            return m
        elif target>arr[m]:
            low=m+1
        else:
            high=m-1
    return -1
def ls():
    arr=[]
    n=int(input("n"))
    for i in range(n):
        element=int(input("elt"))
        arr.append(element)
    return arr
arr=ls()
tg=int(input("tg"))
r=binary(arr,tg)
if r!=-1:
    print(r)
else:
    print("not found")
