import pickle
f=open('student.dat','wb')
s=open('stu.dat','wb')
n=int(input("num"))
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    c=int(input("c"))
    p=int(input("p"))
    m=int(input("m"))
    cs=int(input("cs"))
    tot=e+l+c+p+m+cs
    p=round((tot/6),2)
    data=[nm,e,l,p,c,m,cs,tot,p]
    pickle.dump(data,s)
    if p>90:
        pickle.dump(data,f)
f.close()
f=open('student.dat','rb')
try:
    while True:
        d=pickle.load(f)
        print(d)
except EOFError:
    f.close()
