print("======================================================================")
print("      CASIO    CALCULATOR")
print("======================================================================")
print("which service do you require?:")
print("1)addition")
print("2)subtraction")
print("3)multiplication")
print("4)division")
chs=int(input("enter your service number:"))
if chs==1:
    n=int(input("how many numbers?:"))
    sum=0
    for i in range(n):
        num=int(input("enter the number:"))
        sum+=num
    print(f"ans={sum}")
    
elif chs==2:
    
    n1=int(input("number to be subtracted :"))
    n2=int(input(f"number to be subtracted from{n1}:"))
    print(f" ans={n1-n2}")
    
elif chs==3:
    n1=int(input("1st number:"))
    n2=int(input("2nd number:"))
    print(f" ans={n1*n2}")
elif chs==4:
    try:
        n1=int(input("numerator:"))
        n2=int(input("denominator:"))
        print(f" ans={round(n1/n2,2)}")
    except ZeroDivisionError:
        print("beep beep....denominator cannot be zero")
    
else:
    print("sorry service unavailable... to enjoy more service buy premiuim at rs 999 only")
        
        
