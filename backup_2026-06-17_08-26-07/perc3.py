import pickle
f=open('students.dat','wb')
s=open('std.dat','wb')
n=int(input("n"))
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    m=int(input("m"))
    p=int(input("p"))
    c=int(input("c"))
    cs=int(input("cs"))
    tot=e+p+l+m+c+cs
    perc=round(tot/6,2)
    data=[nm,e,l,m,p,c,cs,tot,perc]
    pickle.dump(data,f)
    if perc>90:
        pickle.dump(data,s)
f.close()
s.close
s=open('std.dat','rb')
try:
    while True:
        data=pickle.load(s)
        print(data)
except EOFError:
    f.close()
