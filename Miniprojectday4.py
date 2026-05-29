# TO Remane all file 

from pathlib import Path
from collections import defaultdict

folder_path = input("Enter folder Path : ").strip()

p = Path(folder_path)

if not p.exists():
    print(f"Sorry! {p.name} doesn't exists")

else:
    image = {".jpeg", ".png", ".gif" , ".bmp",".webp",".tiff",".jpg"}
    counts = defaultdict(list)
    for file in p.rglob("*"):
        if file.is_file():
            ext = file.suffix.lower()
            if ext in image:
                counts[ext].append(file)

    if not counts:
        print( f"\nNo image file in {p.name}")

    else:
        preview_num = 1
        print(f"\nBulk Renamer For {p.name} Folder:")
        print("--"*35)
        print(f"{'File ext':<15} {'FileName':<40} {'Renamed'}")
        print("--"*35)

        for ext , count in sorted(counts.items()):
            print(f"{ext:<15} {len(counts[ext]):<40} Files")
            for file_name in counts[ext]:
                print(f"{'->':<15} {file_name.name:<40} photo_{preview_num}{ext}")
                preview_num += 1

        print("--"*35)
        b = sum(len(file_val) for file_val in counts.values())
        print(f" {'TOTAL FILES':<25} {b} files")

        comf_per = input(f"\nDO want to rename all {b} Files (Yes/No) : " ).strip().capitalize()
        print("--"*35)

        if not comf_per == "Yes":
            print(" -> Renaming Canceled\n")

        else:
            rename_num = 1
            error = 1
            for ext , count in sorted(counts.items()):
                for f_name in counts[ext]:
                    new_name = f"Photo_{rename_num}{ext}"
                    new_filepath = f_name.parent / new_name

                    try:
                        f_name.rename(new_filepath)
                        print(f" {file.name} --> {new_name}")
                        rename_num += 1

                    except FileNotFoundError:
                        print(f"{f_name.name} doesnot exists")
                        error += 1

                    except PermissionError:
                        print(f"{f_name.name} Access Denied! ")
                        error += 1

                    except Exception as e:
                        print(e)
                        error += 1
            
            print('--'*35)
            print(f"According to your request we have renamed all {rename_num} the photofiles")
            print(f" Error fond in {error} no of files")
    



        
