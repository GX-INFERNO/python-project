sum=0
n=int(input("enter"))
while n>0:
    digit=n%10
    sum=sum+digit
    n=n//10
print("SUMIS",sum)
