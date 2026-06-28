import urllib.request
import os
import json
print("welcome to python-o-dictionary")
print("1) search a word")
print("2) my hard words")
print("3) exit")
fa="hard_words.txt"
while True:
    c=int(input("enter the service num:"))
    if c==1:
        wrd=input("enter the word:")
        try:
            url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{wrd}"
            resp=urllib.request.urlopen(url)
            data=json.loads(resp.read().decode())
            mng=data[0]['meanings'][0]['definations'][0]['defination']
            print(f"{wrd}:{mng}")
        except Exception as e:
            print(f" error .....{e}")
        s=int(input("do u want it add it to the hard word list?[1)yes 2)no]:"))
        if s==1:
            with open(fa, "a") as f:
                f.write(f"{wrd}={mng}")
            print("added")
        elif s==2:
            continue
        else:
            print("netgwork issue.....")
            continue
    elif c==2:
        if not os.path.exists(fa):
            print("no hard words encountered yet")
        else:
            with open(fa,"r") as f:
                for i in f:
                    print(i)
    elif c==3:
        print("thank  you")
        break
    else:
        print("service available")
    
