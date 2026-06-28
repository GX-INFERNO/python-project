class Bank():
    def __init__(self,hld):
        self.hld=hld
        self.blnc=0
        self.transaction=[]
    def depo(self,amt):
        self.blnc+=amt
        print(f"{amt}Rs has been creditted")
        self.transaction.append(f"deposited {amt}Rs \n")
    def withd(self,amt):
        if self.blnc < amt :
            print("account balnce insufficient")
            print("check bounce")
        else:
            self.blnc-=amt
            print(f"{amt}Rs has been debitted")
            self.transaction.append(f"withdrawn {amt}Rs \n")
    def show(self):
  
        print(f"{self.hld}:{self.blnc}")
    def mini(self):
        print(f"---------MINI STATEMENT FOR {self.hld}-------")
        for i in self.transaction[-3:
                                  ]:
            print(f" {i}")
    def get_balance(self):
        return self.blnc

print("welcome to BANK OF PYTHON")
nm=input("name:")
hld=Bank(nm)

print("which service do you want?:")
print("1)deposit money")
print("2)withdraw money")
print("3)bank balance")
print("4)mini statement")
print("5)quit")

while True:
    c=int(input("enter the service number:"))
    if c==1:
        d=float(input("enter the amount to be depositd:"))
        hld.depo(d)
    elif c==2:
        w=float(input("enter the amount to be withdrawn:"))
        hld.withd(w)
    elif c==3:
        hld.show()
    elif c==4:
        hld.mini()
    elif c==5:
        print("thank you")
        break
    else:
        print("service not available")
        
        
        
