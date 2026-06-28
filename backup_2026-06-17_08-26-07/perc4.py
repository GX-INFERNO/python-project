import pickle
f=open("students.dat",'wb')
s=open("std.dat",'wb')
n=int(input("n"))
for i in range(n):
    nm=input("nm")
    e=int(input("e"))
    l=int(input("l"))
    p=int(input("p"))
    c=int(input("c"))
    m=int(input("m"))
    cs=int(input("cs"))
    tot=e+l+p+c+m+cs
    perc=round(tot/6,2)
    data=[nm,e,p,l,m,c,cs,tot,perc]
    pickle.dump(data,f)
    if perc>90:
        pickle.dump(data,s)
f.close()
s.close()
s=open("std.dat",'rb')
print("records")
try:
    while True:
        data=pickle.load(s)
        print(data)
except EOFError:
    f.close()
