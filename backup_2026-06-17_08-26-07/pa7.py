smallest=0
largest=0
for i in range(0,5):
    x=int(input("enter:"))
    if(i==0):
        smallest=largest=x
    elif(x<smallest):
        smallest=x
    elif(x>largest):
        largest=x
print(smallest)
print(largest)
    
