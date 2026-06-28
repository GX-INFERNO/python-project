def ls(arr,tg):
    for index ,element in  enumerate(arr):
        if element==tg:
            return index
    return -1
def inp():
    arr=[]
    n=int(input("enter"))
    for i in range(n):
        e=int(input("elt"))
        arr.append(e)
    return arr
arr=inp()
tg=int(input("tg"))
r=ls(arr,tg)
if r!=-1:
    print('elt found ',r)
else:
    print('not found')
    
            
