import pickle
f=open('students.dat','wb')
n=int(input("n"))
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    m=int(input("m"))
    p=int(input("p"))
    c=int(input("c"))
    cs=int(input("cs"))
    data=[nm,e,l,m,p,c,cs]
    pickle.dump(data,f)
f.close()
f=open('students.dat','rb')
try:
    while True:
        data=pickle.load(f)
        print(data)
except EOFError:
    f.close()
