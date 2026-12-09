import hashlib


def calculate_hash(file_path):
    with open(file_path, "rb") as file:
        content = file.read()
        result = hashlib.sha256(content)
        return result.hexdigest()


if __name__ == "__main__":
    print(calculate_hash("test_folder/file1.txt"))