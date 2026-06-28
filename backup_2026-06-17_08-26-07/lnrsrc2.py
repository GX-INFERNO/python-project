def lnr(arr,tg):
    for index,element in enumerate(arr):
        if element==tg:
            return index
    return-1
def ls():
    arr=[]
    n=int(input("n"))
    for i in range(n):
        element=int(input("elt"))
        arr.append(element)
    return arr
arr=ls()
tg=int(input("tg"))
r=lnr(arr,tg)
if r!=-1:
    print(r)
else:
    print("not found")
