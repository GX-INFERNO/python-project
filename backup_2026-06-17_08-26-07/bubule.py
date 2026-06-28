def bubblesort(arr):
    n=len(arr)
    for i in range(n):
        for i in range(n-i-1):
            if arr[i]>arr[i+1]:
                arr[i],arr[i+1]=arr[i+1],arr[i]
def inputlist():
    n=int(input("ELT"))
    arr=[]

    for i in range(n):
        elt=input("enter")
        arr.append(elt)
    return arr
arr=inputlist()
print("orginal",arr)
bubblesort(arr)
print("sorted",arr)

            
