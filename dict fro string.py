s="2nd PU course"
print(s)
d=dict()
for x in s:
    if x in d:
        d[x]+=1
    else:
        d[x]=1
print(d)
