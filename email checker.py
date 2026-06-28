import re
ptn="[a-zA-Z0-9._%+-]+@[a-zA-Z]+\.(com|edu|net)"
eml=input("enter your email:")
if (re.search(ptn, eml)):
    print("valid email")
else:
    print("invalid email")
