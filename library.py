class Book:
    def __init__(self,ti,au):
        self.ti=ti
        self.au=au
        self.abl=True
class Lib:
    def __init__(self):
        self.book=[]
    def add(self,bk):
        self.book.append(bk)
        print("added")
    def bor(self,ti):
        for bk in self.book:
            if bk.ti.lower()==ti.lower():
                if bk.abl==True:
                    bk.abl=False
                    print("borrowed")
                    return
                else:
                    print("book not available right now")
                    return
        print("book not found")
    def ret(self,ti):
        for bk in self.book:
            if bk.ti.lower() == ti.lower():
                if not bk.abl:
                    bk.abl = True
                    print(f" Returned: '{bk.ti}'")
                    return
                else:
                    print(f"️ '{bk.ti}' wasn't borrowed.")
                    return
        print(" not found.")
    def show(self):
        if not self.book:
            print("Library is empty.")
            return
        print("\n Library Collection:")
        for bk in self.book:
            status = " Available" if bk.abl else " Borrowed"
            print(f"  {bk.ti} by {bk.au} — {status}")
print("----------------- LIBRARY O PYTHON----------------")
print("which service do u require")
print("1) add book")
print("2) borrow book")
print("3) return book")
print("4) book list")
print("5)exit")
lib=Lib()
while True:
    c=int(input("service num:"))
    if c==1:
        ti=input("title:")
        au=input("author:")
        bk1=Book(ti,au)
        lib.add(bk1)
    elif c==2:
        ti=input("title:")
        au=input("author:")
        bk1=Book(ti,au)
        lib.bor(ti)
    elif c==3:
        ti=input("title:")
        au=input("author:")
        bk1=Book(ti,au)
        lib.ret(ti)
    elif c==4:
        lib.show()
    elif c==5:
        print("thank you ")
        break
    else:
        print("service not available")
    print("")
                
            
                    
                
        
