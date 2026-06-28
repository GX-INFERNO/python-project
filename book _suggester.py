def bookapi(sub):
    import urllib.request
    import json
    import random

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
sub=input("enter a subject:")
bookapi(sub)
