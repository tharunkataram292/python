import os
import shutil
from pathlib import Path

a=os.getcwd()
print(a)
b=os.listdir()
for file in b:
    print(file)

d=Path(".").glob("*.py")
for file in d:
    print(file)
##file=os.mkdir("data.txt)
#f=os.mkdir("python.txt")
#s=shutil.copy("data.txt","python.txt")
#os.removedirs("data.txt")
os.removedirs("python.txt")