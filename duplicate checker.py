import os
import hashlib

def get_file_hash(filepath):
    with open(filepath,"rb")as f:
        cnt=f.read()
        md5=hashlib.md5(cnt).hexdigest()
        return md5
fld=input("enter the folder to search:")
if not os.path.exists(fld):
    print(f"Error: Folder '{fld}' does not exist!")
    exit()

if not os.path.isdir(fld):
    print(f"Error: '{fld}' is not a directory!")
    exit()
hash_map={}

for root,dirs,files in os.walk(fld):
    for filename in files:
        fp=os.path.join(root,filename)
        fh=get_file_hash(fp)
        if fh not in hash_map:
            hash_map[fh]=[]
        hash_map[fh].append(fp)
print("======DUPLICATES FOUND=======")
dc=0
for fh,paths in hash_map.items():
    if len(paths)>1:
        dc+=1
        print(f"duplicate group:{dc}({len(paths)} files):")
        for path in paths:
            sz=os.path.getsize(path)
            print(f" -{path} ({sz} bytes)")
        print()
if dc==0:
    print("no duplicates were found")
