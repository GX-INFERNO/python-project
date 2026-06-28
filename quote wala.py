import urllib.request
import json
import os
print("welcome to random-o-quote")
print("1) randomy quote")
print("2) show fave list")
print("3) quit")
fa="favourite_quote.txt"
while True:
    c=int(input("enter u r choice:"))
    if c==1:
        

        url= "https://zenquotes.io/api/random"

        try:
    
            resp=urllib.request.urlopen(url)
            qo=json.loads(resp.read().decode())
            data=qo[0]
            print(data['q'])
            print("          -",data['a'])
        
        except:
            print("could not find any quote")
        s=int(input("do u wnt to save this quote?:[1)yes 2)no]:"))
        if s==1:
            with open(fa,"a")as f:
                f.write(f"{data['q']} \n {data['a']}")
            print("added")
        elif s==2:
            continue
        else:
            print("network error.....")
            continue
    elif c==2:
        if not os.path.exists(fa):
            print("no fav yet")
        else:
            with open(fa,"r") as f:
                for i in f:
                    print(i)
    elif c==3:
        print("thank you")
        break
    else:
        print("service unavailable")
        
