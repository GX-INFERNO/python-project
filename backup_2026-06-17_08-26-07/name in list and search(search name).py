n=tuple()
x=int(input("how many"))
for i in range(x):
    num=input(">")
    n=n+(num,)
print(n)
s=input("enter namyou ")
if s in n:
    print("yes")
else:
    print("no")
