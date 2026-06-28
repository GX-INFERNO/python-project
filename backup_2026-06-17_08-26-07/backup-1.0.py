import os
import shutil
from datetime import datetime
tm=datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
print(f"timesatmp:{tm}")
os.makedirs("test_folder", exist_ok=True)
print("folder created")

with open("test.txt","w") as f:
    f.write("faaaaaaaaaaaaaaaahhhhhhhhhhhh")
if os.path.exists("test.txt"):
    shutil.copy("test.txt", "test_folder/")
    print("file copied")
files=os.listdir("test_folder
                 ")
print(f" all files: {files}")
