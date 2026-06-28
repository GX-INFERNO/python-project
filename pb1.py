def prefix(name,gender):
    if(gender=="M" or gender=="m"):
        print("mr.",name)
    elif(gender=="F" or gender=="f"):
        print("mrs.",name)
    else:
        print("enter m or f")
name=input("enter name")
gender=input("enter M or m for male,F or f for female")
prefix(name,gender)
