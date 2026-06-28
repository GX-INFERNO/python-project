import os
os.makedirs("test_dupes",exist_ok=True)
os.chdir("test_dupes")
with open("f1.txt","w") as f:
    f.write("same content")
with open("f2.txt","w") as f:
    f.write("same content")
with open("f3.txt","w") as f:
    f.write("diff content")
with open("f4.txt","w") as f:
    f.write("diff content")
with open("f5.txt","w") as f:
    f.write("same content")
os.makedirs("test_pop",exist_ok=True)
os.chdir("test_pop")
with open("f6.txt","w") as f:
    f.write("same content")
with open("f7.txt","w") as f:
    f.write("diff content")
print("files saved")
