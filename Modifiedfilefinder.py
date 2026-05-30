# Script to find all the file modified under 24hr and print report

from pathlib import Path
from datetime import datetime , timedelta

folder_path = input("Enter Folder Path :").strip()
p = Path(folder_path)    

if not p.exists():
    print(f"{p.name} doesn't exists")

else:
    oneday_ago = datetime.now() - timedelta(hours = 24)
    count = 0

    print(f"\nStat of {p.name} :")
    print("-"*70)
    print(f"{'File Name':<30} {'Modified Time':<22} {'Size':>8}")
    print("-"*70)

    for file in p.rglob("*"):
        if file.is_file():
            stat = file.stat()
            modify_time = datetime.fromtimestamp(stat.st_mtime)

            if modify_time >= oneday_ago:
                count += 1
                formatted = modify_time.strftime("%Y-%m-%d %H:%M")
                size = round(stat.st_size / 1024 , 3)
                
                if size >= 1024 :
                    size = round(size / 1024,2)
                    size = f"{size}MB"
                else:
                    size = f"{size}KB"

                print(f"{file.name:<30} {formatted:<22} {size:>10}")

    print("-"*70)
    if count == 0:
        print("No file modified in last 24 hours")
    
    else:
        print(f"Total {count} file are modify in last 24 hrs\n")

