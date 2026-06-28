import urllib.request
import json
import random

subject = input("Enter a subject: ")
url = f"https://openlibrary.org/subjects/{subject}.json"

try:
    response = urllib.request.urlopen(url)
    data = json.loads(response.read().decode())

    books = data.get("works", [])
    
    if not books:
        print("No books found.")
    else:
        book = random.choice(books)
        title = book.get("title", "Unknown Title")
        
        authors = book.get("authors", [])
        if authors:
            author_name = authors[0].get("author", {}).get("name", "Unknown Author")
        else:
            author_name = "Unknown Author"

        print(f"\n📚 Suggested Book:")
        print(f"   Title: {title}")
        print(f"   Author: {author_name}")

except Exception as e:
    print(f"❌ Error: {e}")
