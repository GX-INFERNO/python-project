import os
fld=input("enter folder name:")
ext=input("enter its extension:")
if not ext.startswith("."):
    ext+="."
print(f"searching for {ext} files in {fld} folder")
c=0
ts=0
for root,dirs,files in os.walk(fld):
    for file in files:
        if file.endswith(ext):
            fp=os.path.join(root, file)
            sz=os.path.getsize(fp)
            print(f"FULL PATH:{fp} SIZE:{sz} bytes")
            c+=1
            ts+=sz
print(f"found {c} files")
print(f"total size:{ts}")
