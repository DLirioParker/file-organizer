import os
import shutil
import time
from tqdm import tqdm
from pathlib import Path

print("\n=========================================")
print("=== Organizer - Organize Your Folders ===")
print("=========================================\n")
path = input("Enter folder path: ")
files = os.listdir(path)
count = 0
start = time.time()

for file in tqdm(files, desc="Organizing"):
    count += 1
    
    extension = Path(file).suffix

    source = os.path.join(path, file)

    target_folder = os.path.join(path, extension)
    if extension == "":
        target_folder = os.path.join(path, "Others")

    os.makedirs(target_folder, exist_ok=True)

    target = os.path.join(target_folder, file)
    
    shutil.move(source, target)
    final_time = round(time.time() - start, 2)


print("\n=======================")
print("======  --DONE--  ======") 
print("=======================\n")
print(f"Files organized: {count}")
print(f"Time: {final_time}")
