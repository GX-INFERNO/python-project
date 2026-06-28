import os
acc="accounts.txt"
class Bank:
    def __init__(self,hld,bln=0):
        self.hld=hld
        self.bln=bln
    def dep(self,amt):
        self.bln+=amt
        print(f"deposited. new balance:{self.bln}")
    def withd(self,amt):
        if self.bln >= amt:
            self.bln-=amt
            print(f"withdrawn. new balance:{self.bln}")
        else:
            print(f"insuficient balance.balance:{self.bln}")
    def __str__(self):
        return f"{self.hld}:{self.bln}"
def load():
    accounts={}
    if not os.path.exists(acc):
        return accounts
    with open(acc,"r") as f:
        for line in f:
            hld,bln=line.strip().split("|")
            accounts[hld]=Bank(hld,float(bln))
    return accounts
def save(accounts):
    with open(acc,"w") as f:
        for hld,a in accounts.items():
            f.write(f"{hld}|{a.bln}\n")
accounts=load()
print("which service do u need?:")
print("1)add acount")
print("2)deposite")
print("3)withdraw")
print("4)check balance")
print("5)exit")
while True:
    c=int(input("service no:"))
    if c==1:
        nm=input("enter name:")
        if nm in accounts:
            print("account already exists")
        else:
            accounts[nm]=Bank(nm)
            save(accounts)
            print("saved")
    elif c==2:
        nm=input("enter name:")
        if nm not in accounts:
            print("account not exist")
        else:
        
            amt=int(input("enter amount"))
            accounts[nm].dep(amt)
            save(accounts)
    elif c==3:
        nm=input("enter name:")
        if nm not in accounts:
            print("account not exist")
        else:
            amt=float(input("emter amount:"))
            
            accounts[nm].withd(amt)
            save(accounts)
    elif c==4:
        nm=input("enter name:")
        if nm not in accounts:
            print("account not exist")
        else:
            print(f"holder:{nm}|balance:{accounts[nm].bln}")
    elif c==5:
        print("thank you")
        break
    else:
        print("service not available")
        
