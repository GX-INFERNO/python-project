import re

def stren(pwd):
    l=len(pwd)
    up=bool(re.search(r'[A-Z]',pwd))
    low=bool(re.search(r'[a-z]',pwd))
    n=bool(re.search(r'\d',pwd))
    sp=bool(re.search(r'[!@#$%^&*()]',pwd))
    if l<6:
        print("password strength: too weak")
    
    elif l<10 and up and low and n and sp:
        print("password strength: strong")
    elif l<10:
        print("password strength: moderate")
    elif l>=10 and up and low and n and sp:
        print("password strength: excellent")
    else:
        print("password strength: good")
pwd=input("which password to test?:")
stren(pwd)

    
    
            
