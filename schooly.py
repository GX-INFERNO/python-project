class Student:
    def __init__(self,nm,gd):
        self.nm=nm
        self.gd=gd
class School:
    def __init__(self):
        self.stu=[]
    def add(self,st):
        self.stu.append(st)
        print(f"added {st.nm}")
    def rem(self,st):
        for s in self.stu:
            if s.nm.lower()==st.lower():
                self.stu.remove(s)
                print("removed")
                return
        print(f"student {st} not found")
    def avg(self):
        if not self.stu:
            return 0
        t=sum(s.gd for s in self.stu)
        return t/len(self.stu)
    def show(self):
        if not self.stu:
            print("no students registered")
            return
        for s in self.stu:
            print(f"{s.nm}:{s.gd}")
print("which service do u require:")
print("1) add student")
print("2) remove student")
print("3) avg grades")
print("4) all students")
print("5) exit")
sc=School()
while True:
    c=int(input("service no:"))
    if c==1:
        nm=input("name:")
        gd=int(input("grades:"))
        st1=Student(nm,gd)
        sc.add(st1)
    elif c==2:
        nm=input("name:")
        gd=int(input("grades:"))
        st1=Student(nm,gd)
        sc.rem(nm)
    elif c==3:
        nm=input("name:")
        gd=int(input("grades:"))
        st1=Student(nm,gd)
        av=sc.avg()
        print(f"the average is :{av}")
    elif c==4:
        sc.show()
    elif c==5:
        print("thank you")
        break
    else:
        print("service not availablr")
        
