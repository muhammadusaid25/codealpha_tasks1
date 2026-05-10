


import shutil
import os

source_directory = input("Enter Directory/Folder location: ")
try:
    all_files = os.listdir(source_directory)
except:
    print("no such directory found in system...")
    quit()

jpg_files = [ f for f in all_files if f.lower().endswith((".jpg", ".jpeg")) ]

if not jpg_files:
    print("no jpg or jpeg file found in the provided directory")
else:
    print("These are the jpg files present in the provided directory")
    for i in jpg_files:
        print(i)
    destination_directory = input("Enter Directory/Folder location...\nWhere you want to move these jpg files: ")
    try:
        if not os.path.exists(destination_directory):
            raise FileNotFoundError

    except FileNotFoundError:
        print("No such directory found in system.")
        quit()

    for i in jpg_files:
        shutil.move(source_directory+fr"\{i}", destination_directory)

    print(f"ALL JPG Files Successfully moved from {source_directory} to {destination_directory}")






