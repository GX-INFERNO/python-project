def si(p,r,t):
    s=(p*r*t)/100
    return s
def ci(p,r,t):
    cx=p*(1+r/100)**t
    c=cx-p
    return c
p=float(input("p"))
r=float(input("r"))
t=float(input("t"))
s=si(p,r,t)
c=ci(p,r,t)
d=c-s
print(round(s,2))
print(round(c,2))
print(round(d,2))
