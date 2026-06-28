print("============================================================")
print("        OTP OR PASSWORD GENERATOR")
print("============================================================")
print("")
import random
print("1) otp genrator")
print("2) password genrator")
c=int(input("which service do u want?:"))
if c==1 :
    num=['1','2','3','4','5','6','7','8','9','0']
    n=int(input("how many digit?:"))
    otp=[]
    for i in range(n):
        r=random.randint(0,9)
        f=num[r]
        otp.append(f)
    
    print(" your", n ,"digit otp is:", (''.join(otp)))
elif c==2:
    n=int(input("how many digit?:"))
    wrd=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','x','y','z','Q','W','E','R','T','Y','U','I','O','P','L','K','J','H','G','F','D','S','A','Z','X','C','V','B','N','M','1','2','3','4','5','6','7','8','9','0']
    pas=[]
    for i in range(n):
        r=random.randint(0,59)
        elt=wrd[r]
        pas.append(elt)
    print(" your", n ,"digit password is:",(''.join(pas)))
    
    
