n=int(input('enter no'))
r={}
for i in range(n):
    print("enter detail",i+1)
    rn=int(input("rol no"))
    nm=input("NAME")
    m=int(input("marks"))
    r[rn] = [nm,m]
print(r)
for s in r:
    if r[s][1]>75:
        print(r[s][0])
