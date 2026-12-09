from hash_scanner import calculate_hash


def load_signatures():

    signatures = set()

    with open("signatures.txt", "r") as file:

        for line in file:

            signature = line.strip()

            if signature:
                signatures.add(signature)

    return signatures


test_signatures = load_signatures()


def scan_local(file_path):

    file_hash = calculate_hash(file_path)

    if file_hash in test_signatures:
        return "Test signature detected"

    else:
        return "Unknown"


if __name__ == "__main__":
    result = scan_local("test_folder/file1.txt")
    print(result)