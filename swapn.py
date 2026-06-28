def swapn (a,b):
    if(a>b):
        return(b,a)
    else:
        return(a,b)
a=int(input("ENTER"))
b=int(input("ENTER"))
a,b=swapn (a,b)
print(a,b)
