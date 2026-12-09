import requests
import os
from dotenv import load_dotenv
from hash_scanner import calculate_hash

load_dotenv()

api_key = os.getenv("VIRUSTOTAL_API_KEY")


def scan_file(file_path):

    try:

        if not api_key:
            return "API key missing"

        file_hash = calculate_hash(file_path)

        url = "https://www.virustotal.com/api/v3/files/" + file_hash

        headers = {"x-apikey": api_key}

        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:

            data = response.json()

            stats = data["data"]["attributes"]["last_analysis_stats"]

            malicious = stats["malicious"]
            suspicious = stats["suspicious"]

            if malicious > 0:
                return "Malicious"

            elif suspicious > 0:
                return "Suspicious"

            elif stats["harmless"] + stats["undetected"] > 0:
                return "No threats detected"

            else:
                return "Unknown"

        elif response.status_code == 404:
            return "Unknown"

        elif response.status_code == 429:
            return "API limit reached"

        else:
            return "API error: " + str(response.status_code)

    except FileNotFoundError:
        return "File not found"

    except PermissionError:
        return "Permission denied"

    except OSError:
        return "File access error"

    except requests.exceptions.Timeout:
        return "Connection timeout"

    except requests.exceptions.ConnectionError:
        return "Connection error"

    except (KeyError, ValueError, TypeError):
        return "Invalid server response"

    except requests.exceptions.RequestException:
        return "Request error"

if __name__ == "__main__":
    result = scan_file("test_folder/file1.txt")
    print(result)