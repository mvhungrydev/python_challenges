import sys
import argparse
from pathlib import Path
import os
import hashlib

## This code is for parsing the folder path from command line arguments or user input.
parser = argparse.ArgumentParser()
parser.add_argument("--path")
parser.add_argument("--exclude", action="append", default=[])
args = parser.parse_args()


if args.path:
    path = args.path
elif len(sys.argv) > 1:
    path = sys.argv[1]
else:
    path = input("Enter folder path: ")

# os.chdir("python_challenges/02_directory_inventory")
# %%
dict_list = []
for file in Path(path).rglob("*"):
    if file.is_file():
        if file.suffix not in args.exclude:
            stat = file.stat()
            print(f"relative path: {file.relative_to(path)}")
            print(f"size: {stat.st_size} bytes")
            print(f"modified: {stat.st_mtime}")
            print(f"extension: {file.suffix}")
            print(
                f"md5 hash of the file: {hashlib.md5(file.read_bytes()).hexdigest()} \n\n"
            )
            new_dict = {
                "relative_path": str(file.relative_to(path)),
                "size": stat.st_size,
                "modified": stat.st_mtime,
                "extension": file.suffix,
                "md5": hashlib.md5(file.read_bytes()).hexdigest(),
            }
            dict_list.append(new_dict)

with open("inventory.json", "w") as f:
    f.write(str(sorted(dict_list, key=lambda x: x["relative_path"])))
# %%
"""
    path = "/Users/mkevelasco/vscode_projects/All_Testing/python_challenges/02_directory_inventory/sample_dir"

"""
