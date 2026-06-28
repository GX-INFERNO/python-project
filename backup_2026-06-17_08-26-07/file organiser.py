import os
import shutil

fld=input("enter the folder name:")
for fl in os.listdir(fld):
    fp=os.path.join(fld, fl)

    if not os.path.isfile(fp):
        continue
    if '.' in fp:
        ext=fp.split('.')[-1]
    else:
        ext="no extension"
    df=os.path.join(fld, ext)
    os.makedirs(df, exist_ok=True)

    shutil.move(fp,os.path.join(df, fl))
    print(f"moved {fl} to {ext}")
