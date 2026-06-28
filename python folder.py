import os

os.makedirs("test_inspector", exist_ok=True)
os.chdir("test_inspector")

with open ("text.txt", "w") as f:
    f.write("text,text,text")
with open ("python.py","w") as f:
     f.write("print('Hello')\n")
with open ("csvx.csv", "w") as f:
    f.write("csv,csv")
with open ("binary.bin", "wb") as f:
    f.write(b'x001/002/003')
print("files saved in 'test_inspect' folder")


