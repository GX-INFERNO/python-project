def lsr(arr,target):
    for index,element in enumerate(arr):
        if element==target:
            return index
    return -1
def ls():
    arr=[]
    n=int(input("n"))
    for i in range(n):
        element=int(input("elt"))
        arr.append(element)
    return arr
arr=ls()
target=int(input("target"))
result=lsr(arr,target)
if result!=-1:
    print('found at',result)
else:
    print("not found")

    
