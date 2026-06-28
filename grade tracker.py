class student:
    def __init__(self,nm):
        self.nm=nm
        self.gd=[]
    def grade(self,gd):
        self.gd.append(gd)
        
    def average(self):
        n=len(self.gd)
        s=0
        for i in range(n):
          
           s+=self.gd[i]
        a=s/n
        return a 
    def rank(self,av):
        
        if av > 90:
            print("A grade")
        elif av > 80:
            print("B grade")
        elif av > 70:
            print("C grade")
        elif av > 50:
            print("D grade")
        else:
            print("fail")
print(" -------------PYTHON SCHOOL.co-----------------")
nm=input("enter student name")
stud=student(nm)
for i in range(6):
    gd=int(input(f"enter subject {i+1} marks:"))
    stud.grade(gd)
av=stud.average()
print(f" average is:{av}")
stud.rank(av)
        
