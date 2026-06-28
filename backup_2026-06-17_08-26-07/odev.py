while True:
    dc=input("enter a number or quit")
    if dc=="quit":
        break
    try:
        num=int(dc)
    except ValueError:
        print ("please input only numbers ")
        continue
    if num % 2 == 0:
        print ("number is even")
    else:
        print ("number is odd")
    
