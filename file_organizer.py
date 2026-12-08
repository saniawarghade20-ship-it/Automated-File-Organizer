
import os
import shutil
from pathlib import Path

print("================================")
print("     AUTOMATED FILE ORGANIZER")
print("================================")

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"],
}

folder_path = input("Enter folder path: ")
source = Path(folder_path)

if os.path.isdir(source):

    print("\nFolder found successfully!")

    files = [f for f in source.iterdir() if f.is_file()]
    operations = []

    for file in files:

        extension = file.suffix.lower()
        category = "Others"

        for folder, extensions in file_types.items():
            if extension in extensions:
                category = folder
                break

        destination_folder = source / "Organized" / category
        destination = destination_folder / file.name

        count = 1
        while destination.exists():
            new_name = f"{file.stem}_{count}{file.suffix}"
            destination = destination_folder / new_name
            count += 1

        operations.append((file, destination))

    print("\nFiles to be moved:")

    for file, destination in operations:
        print(file.name, "->", destination.parent.name)

    choice = input("\nDo you want to move these files? (yes/no): ").lower()

    if choice == "yes":

        for file, destination in operations:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(destination))

        print("\nFiles organized successfully!")

        print("\n========== ORGANIZATION REPORT ==========")

        for folder, extensions in file_types.items():
            category_folder = source / "Organized" / folder

            if category_folder.exists():
                count = len(list(category_folder.iterdir()))
            else:
                count = 0

            print(folder, ":", count, "files")

        others_folder = source / "Organized" / "Others"

        if others_folder.exists():
            others_count = len(list(others_folder.iterdir()))
        else:
            others_count = 0

        print("Others:", others_count, "files")

        print("=========================================")
    else:
        print("\nOperation cancelled.")

else:
    print("Invalid folder path!")
    

