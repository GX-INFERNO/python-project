import pickle
n=int(input("N"))
f=open("student.dat",'wb')
for i in range(n):
    nm=input("nm")
    e=int(input("e"))
    l=int(input("l"))
    m=int(input("m"))
    p=int(input("p"))
    c=int(input("c"))
    cs=int(input("cs"))
    data=[nm,e,l,m,p,c,cs]
    pickle.dump(data,f)
f.close()
f=open("student.dat",'rb')
print("record")
try:
    while True:
        data=pickle.load(f)
        print(data)
except EOFError:
    f.close()
