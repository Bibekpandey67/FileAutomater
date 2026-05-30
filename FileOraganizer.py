#Program to Organize file according to their extension in sub-folder

import shutil
from pathlib import Path
from collections import defaultdict


def move_file(file , destination_folder):
    # TO MOVE THE FILE INTO DESIERED FOLDER
    destination_folder.mkdir(parents = True , exist_ok = True)
    try:
        shutil.move(str(file) , destination_folder / file.name)
        return True

    except PermissionError:
        print(f"  Skipped: {file.name} (permission denied)")
        return False

    except Exception as e:
        print(f"Error: {file.name} as {e}")
        return False

folder_path = input("Enter folder Path : ").strip()
p = Path(folder_path)

if not p.exists():
    print(f"{p.name} doesn't exist")

else:
    counts = defaultdict(list)
    for file in p.rglob("*"):
        if file.is_file():
            ext = file.suffix.lower() or "(no_ext)"
            counts[ext].append(file)

    
    if not counts:
        print(f"No file in {p.name}")

    else:
        seen_name = set()
        dup_folder = p / "dup_folder"
        file_count = 0
        duplicate = 0

        print(f"\nOrganizing {p.name} :")
        print("-"*70)
        
        for ext , files in sorted(counts.items()):
            target_folder = p / f"folder_{(ext.lstrip('.'))}"

            for file in files:
                name = file.name if len(file.name) <= 25 else file.name[:25] + "..."

                if file.name not in seen_name:
                    seen_name.add(file.name)
                    if move_file(file , target_folder):
                        print(f"{name:<30} --> {target_folder.name}")
                        file_count += 1

                else:
                    if move_file(file , dup_folder):
                        print(f"{name:<30} --> {dup_folder.name} (duplicate)")
                        duplicate += 1

        print("-"*70)
        print(f"Moved file : {file_count} Duplicate : {duplicate}")
            
