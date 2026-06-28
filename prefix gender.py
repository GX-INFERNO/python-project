def pr (n,g):
    if(g=="M" or g=='m'):
        print("MR",n)
    elif(g=="F" or g=='f'):
        print("MRs",n)
    else:
        print("ENTER MF")
n=input("ENTER")
g=input("M OR F")
pr(n,g)
