from local_scanner import scan_local
from api_scanner import scan_file


def scan_combined(file_path):

    try:
        local_result = scan_local(file_path)

        if local_result == "Test signature detected":
            return local_result

        else:
            api_result = scan_file(file_path)
            return api_result

    except FileNotFoundError:
        return "File not found"

    except PermissionError:
        return "Permission denied"

    except OSError:
        return "File access error"


if __name__ == "__main__":
    result = scan_combined("test_folder/file1.txt")
    print(result)