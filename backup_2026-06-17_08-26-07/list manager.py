print ("=================================================================")
print ("        LIST MANAGER")
print ("=================================================================")
print ("")
print ("welcome:")
print ("1) view:")
print ("2) add:")
print ("3) delete:")
print ("4) clear the list:")
print ("5) exit:")
items=[]
while True:
    chs=int(input("enter your choice:"))
    if chs==1 :
        if not items:
            print("list is empty")
        else:
            for i, item in enumerate(items,1):
                print(i,") ",item)
    elif chs==2:
        elt=input("what to add?:")
        items.append(elt)
        print("added")
    elif chs==3:
        n=int(input("which number to delte:?"))
        items.pop(n-1)
        print("deleted")
    elif chs==4:
        items.clear()
        print("cleared")
    elif chs==5:
        print("thank you")
        break
    else:
        print("please enter 1,2,3,4,5 only")
