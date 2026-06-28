import pickle
n=int(input("n"))
f=open("student.dat",'wb')
s=open("std.dat",'wb')
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    m=int(input("m"))
    c=int(input("c"))
    p=int(input("p"))
    cs=int(input("cs"))
    tot=e+l+m+c+p+cs
    perc=round(tot/6,2)
    data=[nm,e,l,m,c,p,cs,tot,perc]
    pickle.dump(data,f)
    if perc>90:
        pickle.dump(data,s)
f.close()
s.close()
s=open("std.dat",'rb')
f=open("student.dat",'rb')
print("record with 90")
try:
    while True:
        data=pickle.load(s)
        print(data)

except EOFError:
    s.close()
        
    
