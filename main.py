import os

def scan_folder(folder_path):
    files = os.listdir(folder_path)

    for file in files:
        path = os.path.join(folder_path, file)

        if os.path.isfile(path):
            print("File:", file)

        elif os.path.isdir(path):
            print("Folder:", file)
            scan_folder(path)
scan_folder("test_folder")