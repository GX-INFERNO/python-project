import pickle
f=open('student.dat','wb')
n=int(input("num"))
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    c=int(input("c"))
    p=int(input("p"))
    m=int(input("m"))
    cs=int(input("cs"))
    data=[nm,e,l,p,c,m,cs]
    pickle.dump(data,f)
f.close()
f=open('student.dat','rb')

try:
    while True:
        d=pickle.load(f)
        print(d)
except EOFError:
    f.close()
    
