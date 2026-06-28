def simpint(p,r,t):
    s=p*r*t/100
    return s
def compint(p,r,t):
    c=p*(1+r/100)**t
    a=c-p
    return a
p=float(input("p"))
t=float(input("t"))
r=float(input("r"))
s=simpint(p,r,t)
c=compint(p,r,t)
d=c-s
print(round(s,2))
print(round(c,2))
print(round(d,2))
