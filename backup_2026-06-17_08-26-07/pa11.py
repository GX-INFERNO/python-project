n=int(input("ENTER"))
temp=n
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
if(reverse==temp):
    print("YES")
else:
    print("NO")
