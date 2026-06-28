import hashlib
def showtxt(text):
    print(f"text:{text}")
    print(f"md5:{hashlib.md5(text.encode()).hexdigest()}")

showtxt("hello world")
showtxt("hello world!")
showtxt("Hello world")
showtxt("faah")
