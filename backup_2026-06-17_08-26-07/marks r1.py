import pickle
f=open("student.dat",'wb')
n=int(input("NUM"))
for i in range(n):
    e=int(input("e"))
    l=int(input("l"))
    c=int(input("c"))
    p=int(input("p"))
    m=int(input("m"))
    cs=int(input("cs"))
    data=[e,l,c,p,m,cs]
    pickle.dump(data,f)
f.close()
f=open("student.dat",'rb')

try:
    while True :
        a=pickle.load(f)
        print(a)
except EOFError:
    f.close()
        
        
