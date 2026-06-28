import pickle
f=open('student.dat','wb')
s=open('stu.dat','wb')
n=int(input("num"))
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    p=int(input("p"))
    c=int(input("c"))
    m=int(input("m"))
    cs=int(input("cs"))
    t=e+l+c+m+p+cs
    p=round(t/6,2)
    data=[nm,e,l,p,c,m,cs]
    pickle.dump(data,f)
    if p>90:
        pickle.dump(data,s)
        
f.close()
s=open('stu.dat','rb')
try:
    while True:
        d=pickle.load(s)
        print(d)
except EOFError:
    f.close()
