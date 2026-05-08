import os
import shutil
from pathlib import Path

path = input("Enter folder path: ")
files = os.listdir(path)
#new_folder = None

print(files)

for file in files:
    extension = Path(file).suffix

    source = os.path.join(path, file)

    target_folder = os.path.join(path, extension)
    if extension == "":
        target_folder = os.path.join(path, "Others")

    os.makedirs(target_folder, exist_ok=True)

    target = os.path.join(target_folder, file)
    
    shutil.move(source, target)

print("\n============")
print("====DONE====") 
print("============\n") 