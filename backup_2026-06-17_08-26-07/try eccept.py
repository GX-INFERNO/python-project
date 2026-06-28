
a=int(input("ENTER"))
b=int(input("ENTER"))
try:
    if a==b:  
       raise Exception("1 wala error")  
    print(a/b)
except ZeroDivisionError:
    print("o walla error")
except Exception as e:
    print(e)

    
    

