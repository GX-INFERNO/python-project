import time
import urllib.request

start = time.time()
response = urllib.request.urlopen("https://openlibrary.org/subjects/fiction.json")
data = response.read()
end = time.time()

print(f"Time taken: {end - start:.2f} seconds")
