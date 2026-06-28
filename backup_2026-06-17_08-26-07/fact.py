print ("================================================================")
print (" factorial of a number")
print ("================================================================")
print ("")
n=int(input("enter the num:"))
if n==0:
    print ("factorial is 1")
elif n<0:
    print ("factorial is not defined")
else:
    
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    print ("factorial is :",fact)
    
