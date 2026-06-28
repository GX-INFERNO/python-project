print("==============================================================")
print("even odd ")
print("==============================================================")
print("")
print("type quit to exit")
while True:
    num=input("enter :")
    if num=="quit":
        break
    try:
        
        n=int(num)
        if n%2==0:
            print(f"{n} is even")
        else:
            print(f"{n} is odd")
    except:
        print("please enter number or quit")
