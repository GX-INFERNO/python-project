import urllib.request
import json
import random
import os
print("welcome to random-o-library")
print("1) randomy book")
print("2) show fave list")
print("3) quit")
fa="favourite_book.txt"
while True:
    c=int(input("enter u r choice:"))
    if c==1:
        
        sub=input("enter a subject:")
       

        url=f"https://openlibrary.org/subjects/{sub}.json"
        try:
            resp=urllib.request.urlopen(url)
            js=resp.read().decode()
            data=json.loads(js)
    
            books=data.get("works",[])
            if not books:
                print("library closed...no books")
            else:
                book=random.choice(books)
                ti=book.get("title","unknown")
                authors = book.get("authors", [])
                if authors:
                    # Try both possible structures
                    if "author" in authors[0]:
                        author_name = authors[0]["author"].get("name", "Unknown Author")
                    else:
                        author_name = authors[0].get("name", "anonymous")
                else:
                    author_name = "Unknown "
            print("suggested book:")
            print(f"title:{ti}")
            print(f"author:{author_name}")
        except Exception as e:
            print(f"books were not deliverd .....{e}")
        s=int(input("would u like to add this to ur fave list?[1)yes 2)no]:"))
        if s==1:
            with open(fa,"a")as f:
                f.write(f"{ti}-{author_name}")
                print("added")
        elif s==2:
            continue
        else:
            print("could not get it.....contniung")
            continue
    elif c==2:
        with open(fa,"r") as f:
            
            if not os.path.exists(fa):
                print("no book in fav yet")
            else:
                for line in f:
                    print(line,"\n")
    elif c==3:
        print("thank you")
        break
    else:
        print("service not available")
