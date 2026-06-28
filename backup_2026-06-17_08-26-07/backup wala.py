import os
import shutil
from datetime import datetime
print('='*20,"backup wala",'='*20)
fld=input("enter folder path to backup:")
ts=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
bf=f"backup_{ts}"
os.makedirs(bf)
for f in os.listdir(fld):
    fp=os.path.join(fld, f) 
    if os.path.isfile(fp):
        shutil.copy2(fp, bf)
print(f"backup completed to {bf}")
