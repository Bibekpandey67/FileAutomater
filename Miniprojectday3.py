# TO Create backup of the directory 

import shutil
from pathlib import Path
from datetime import datetime

today = datetime.today()
tdy = today.date()

folder_path = input("Enter the folder Path : ").strip()
p = Path(folder_path)

if not p.exists():
    print(f"Folder {p.name} doesn't exists")

else:
    backup_name = p.parent / (f"{p.name}_{tdy}")
    if backup_name.exists():
        print(f"Back up file {backup_name.name} already exists")
    
    else:
        try:
            shutil.copytree(p,backup_name)
            print(f"Backup created : {backup_name.name}")

        except PermissionError:
            print("Access Denied!")

        except Exception as e:
            print(f"Error : {e}")

