def si(p,r,t):
    s=p*r*t/100
    return s
def ci(p,r,t):
    s=p*(1+r/100)**t
    a=s-p
    return a
p=float(input("p"))
r=float(input("r"))
t=float(input("t"))
c=ci(p,r,t)
s=si(p,r,t)
d=c-s
print(round(s,2))
print(round(c,2))
print(round(d,2))

