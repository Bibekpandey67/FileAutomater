# To analysis the folder and subfolder and find the no.of file according to the type

import os
from pathlib import Path
from collections import defaultdict

folder_path = input("Enter the folder Path : ")
p = Path(folder_path)

if not p.exists:
    print("Folder doesnot exist")

else:
    record = defaultdict(list)
    for file in p.rglob("*"):
        if file.is_file():
            ext = file.suffix.lower() or "(no extension)"
            record[ext].append(file.name)
    
    if not record:
        print(f"No file exists in {p.name}")

    else:
        print("\n")
        print("-"*35)
        print(f"Analysis of {p.name} folder :")
        print("-"*35)

        for ext , count in sorted(record.items()):
            print(f"\n {ext:<15} {len(record[ext])} Files")
            for val_name in record[ext]:
                print(f" {'->':>15} {val_name}")
    
    print("-"*35)
    print(f" {'Total':<15} {sum(len(file_val) for file_val in record.values())} files")
    print("-"*35)

    