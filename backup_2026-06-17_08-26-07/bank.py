def si(p,r,t):
    s= p*r*t/100
    return s
def ci(p,r,t):
    c= p*(1+r/100)**t
    cis=c-p
    return cis
p=float(input("principal"))
r=float(input("rate"))
t=float(input("time"))
s=si(p,r,t)
c=ci(p,r,t)
d=c-s
print("s=",round(s,2))
print("c=",round(c,2))
print("d=",round(d,2))
