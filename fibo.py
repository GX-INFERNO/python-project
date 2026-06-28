def fibo(n):
    num1=0
    num2=1
    nextnum=num2
    count=2
    print(num1," ",num2,end=" ")
    while count<n:
        print(nextnum,end=" ")
        count+=1
        num1,num2=num2,nextnum
        nextnum=num1+num2

        
        
n=int(input("enter"))
fibo(n)
