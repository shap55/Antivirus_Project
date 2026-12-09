import os
from combined_scanner import scan_combined


def scan_folder(folder_path):

    files = os.listdir(folder_path)

    for file in files:

        path = os.path.join(folder_path, file)

        if os.path.islink(path):
            continue

        if os.path.isfile(path):

            result = scan_combined(path)

            print("File:", path)
            print("Result:", result)
            print("--------------------")

            if result == "API limit reached":
                return False

        elif os.path.isdir(path):

            if scan_folder(path) == False:
                return False

    return True


if __name__ == "__main__":
    scan_folder("test_folder")