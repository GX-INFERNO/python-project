
from kar import Car

print("car class")
b=input("car brand?:")
m=input("car model?:")
y=input("manufacture year?:")
c=input("car colour?:")
car_1=Car(b,m,y,c)


print("welcome to asphalt 1.0")
print("game rules;")
print("1) accelerate")
print("2) brakes")
print("3) left")
print("4) right")
print("5) park")
print("6) info")
print("7) leave the car")
while True:
    c=int(input("enter the control:"))
    if c==1:
        print("vroooooooom")
        car_1.acc()
    elif c==2:
        print("screeeeeeeech")
        car_1.dec()
        
    elif c==3:
        car_1.left()
    elif c==4:
        car_1.right()
    elif c==5:
        car_1.park()
    elif c==6:
        car_1.info()
    elif c==7:
        if car_1.speed==0:
            print('getting out')
            break
        else:
            print("could not get out,car is too fast")
    else:
        print("honk honk HONK.....sorry..could not hear")
        
        
