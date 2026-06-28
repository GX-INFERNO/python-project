class Teacher:
    def __init__(self,nm,sub):
        self.nm=nm
        self.sub=sub
class School:
    def __init__(self):
        self.tea=[]
    def add(self,te):
        for t in self.tea:
            
            if t.nm.lower()==te.nm.lower():
                print("teacher already present")
                return
        self.tea.append(te)
        print(f"saved {te.nm}")
    def rem(self,nm):
        for t in self.tea:
            if t.nm.lower()==nm.lower():
                print("teacher removed")
                self.tea.remove(t)
                return
        print("teacher not found")
    def show(self):
        if not self.tea:
            print("no teachers present")
        else:
            for t in self.tea:
                print(f"{t.nm}:{t.sub}")
print("which service do you require?:")
print("1) add teacher")
print("2) remove teacher")
print("3) show all teachers")
print("4) quit")
sc=School()
while True:
    c=int(input("enter u r choice:"))
    if c==1:
        nm=input("name:")
        sub=input("subject:")
        te=Teacher(nm,sub)
        sc.add(te)
    elif c==2:
        nm=input("name:")
        sub=input("subject:")
        te=Teacher(nm,sub)
        sc.rem(nm)
    elif c==3:
        sc.show()
    elif c==4:
        print("thank you")
        break
    else:
        print("service not available")
        
                
    
        
