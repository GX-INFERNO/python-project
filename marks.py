import pickle
f=open('student.dat','wb')
n=int(input("n"))
for i in range(n):
    nm=input("name")
    e=int(input("e"))
    l=int(input("l"))
    p=int(input("p"))
    c=int(input("c"))
    m=int(input("m"))
    cs=int(input("cs"))
    data=[nm,e,l,p,c,m,cs]
    pickle.dump(data,f)
f.close()
f=open("student.dat",'rb')
print("records are")
try:
    while True:
        data=pickle.load(f)
        print(data)
except EOFError:
    f.close()
