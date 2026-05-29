# To print out the file with thier size in KB/MB

import os
from datetime import datetime


folder_name = input("Enetr the folder name : ").strip()
count = 0 
date = datetime.today()
print(f"Code is run on {date}")

if not os.path.exists(folder_name):
    print("Sorry ! The folder doesnot exist!")

else:
    files = os.listdir(folder_name)
    count = 0

    for file in files:
        full_path = os.path.join(folder_name,file)
        if os.path.isfile(full_path):
            count  += 1
            size = os.stat(full_path).st_size
            size_kb = round(size / 1024,2 )
            if size_kb > 1024 :
                size_mb = round(size_kb / 1024,2)
                print(f"File Name : {file} ")
                print(f"Size of File : {size_mb} MB")
                print(f"--"*20)
            else:
                print(f"File Name : {file}")
                print(f"Size of File : {size_kb} Kb")
                print(f"--"*20)

print(f"No of file : {count}")
