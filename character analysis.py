n=input("ENTER")
tc=len(n)
print("TOTAL CHARACTERS",tc)
ts=ta=td=0
for i in n:
    if i.isalpha():
        ta+=1
    elif i.isdigit():
        td+=1
    else:
        ts+=1
print(ta)
print(td)
print(ts)
tsc=0
for j in n:
    if j.isspace():
        tsc+=1
print(tsc+1)
