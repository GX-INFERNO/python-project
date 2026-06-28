x=float(input("enter no1"))
y=float(input("enter no2"))
z=float(input("enter no3"))
if(x>y and x>z):
    print("largest",x)
elif(x<y and y>z):
    print("largest",y)
else:
    print("largest:",z)
