import os
from datetime import datetime
fld=input("enter pathway or enter for current directory:")
if not fld:
    fld="."
if not os.path.exists(fld):
    print("folder donot exist")
    exit()
print("==================file inspector===================")
print(f"location:{os.path.abspath(fld)}")
print()
file=[f for f in os.listdir(fld) if os.path.isfile(os.path.join(fld,f))]
print(f"no of files found:{len(file)}")
tot_size=0
for i, filename in enumerate(file, 1):
    filepath=os.path.join(fld, filename)
    size=os.path.getsize(filepath)
    tot_size+= size

    if filename.endswith(".txt"):
        ft="text file"
    elif filename.endswith(".py"):
        ft="python file"
    elif filename.endswith(".csv"):
        ft="CSV file"
    elif filename.endswith(".bin"):
        ft="binary file"
    else:
        ft="unknown type"
    rd="yes" if os.access(filepath, os.R_OK) else "no"
    wt="yes" if os.access(filepath, os.W_OK) else "no"
    tm=os.path.getmtime(filepath)
    md=datetime.fromtimestamp(tm).strftime("%Y-%m-%d %H:%M:%S")
    print(f"{i}){filename}")
    print(f" size:{size} bytes")
    print(f"type:{ft}")
    print(f" readable:{rd}")
    print(f" writeable:{wt}")
    print(f" modified:{md}")
    print()
print(f' total size:{tot_size}')
