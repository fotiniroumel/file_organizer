import os
import shutil

path = input("Enter the folder path: ")

files = os.listdir(path)

for file in files:

    source = os.path.join(path, file)

    if not os.path.isfile(source):
        continue

    name, extension = os.path.splitext(file)
    extension = extension.lower()

    if extension == ".pdf":
        destination_folder = os.path.join(path, "PDF")

    elif extension == ".docx":
        destination_folder = os.path.join(path, "DOCX")

    elif extension == ".mp3":
        destination_folder = os.path.join(path, "MP3")

    elif extension == ".jpg":
        destination_folder = os.path.join(path, "JPG")

    elif extension == ".exe":
        destination_folder = os.path.join(path, "EXE")
    elif extension == ".jpeg":
        destination_folder = os.path.join(path, "JPEG")
    elif extension == ".xlsx":
        destination_folder = os.path.join(path, "XSLX")
    elif extension == ".png":
        destination_folder = os.path.join(path, "PNG")
    else:
        print(f"Skipped: {file}")
        continue

    if not os.path.exists(destination_folder):
        os.mkdir(destination_folder)

    destination = os.path.join(destination_folder, file)

    shutil.move(source, destination)

    print(f"Moved: {file} → {destination_folder}")

print("All supported files have been organized!")