s=0
l=0
for a in range(0,5):
    x=int(input("ENTER"))
    if a==0:
        s=l=x
    if x<s:
        s=x
    if x>l:
        l=x
print("small",s)
print("LARGE",l)
