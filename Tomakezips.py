#Imports
import zipfile
from pathlib import Path
from collections import defaultdict
from datetime import datetime, timedelta

#Validation of folder 

folder_path = input("Enter Folder Path : ").strip()
p = Path(folder_path)



if not p.exists():
    print(f"Sorry! {p.name} doesn't exists")

else:

    #Week Ago

    week_ago = datetime.now() - timedelta(days = 7)
    

    record = defaultdict(list)
    # Validation of older file

    for files in p.rglob("*"):
        if files.is_file():
            stat = files.stat()
            raw_time = stat.st_mtime
            modify_time = datetime.fromtimestamp(raw_time)

            if modify_time < week_ago: # TO Check older File
                ext = files.suffix.lower() or "(no_ext)"
                record[ext].append(files)

    # TO Check if it has older file or not

    if not record:
        print(f"No older file in {p.name}")

    else:
        # TO Make Archive sub folder 
        archive_folder = p / "archive"
        archive_folder.mkdir(parents = True , exist_ok = True)

        # FOR File counting  

        file_count = 0
        zip_count = 0

        # For output

        print(f"\nOrganizing the file into archive {p.name}")
        print("-"*70)
        print(f"{'Archive folder':<30} {'No of file':22} {'Size':>8}")
        print("-"*70)

        for ext , files in sorted(record.items()):
            zip_name = f"archive_{ext.lstrip('.')}.zip"
            zip_path = archive_folder / zip_name
            # TO Count No of zipp in file and its size
            zipped = 0
            zipped_size = 0

            try :
                with zipfile.ZipFile(zip_path , "w" , zipfile.ZIP_DEFLATED) as zf:
                    for file in files:
                        zf.write(file , file.name)
                        zipped += 1
                        zipped_size += file.stat().st_size

                    zip_size_kb = round(zipped_size / 1024, 2)

                    print(f"{zip_name:<30} {zipped:<22} {zip_size_kb:>6}KB")
                    file_count += zipped
                    zip_count += 1

            except PermissionError:
                print(f"{zip_name:<30} Perssion Denied")

            except Exception as e:
                print(f"{zip_name:<30} Error:{e}")

        print("-"*70) 
        print(f"Total {file_count} files archive into {zip_count} Zips")
        print(f"Locations : {archive_folder}\n")   
