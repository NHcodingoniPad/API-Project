"""Here are all the functions related to the API communication"""
import urllib.request
import urllib.error

PASSWORD_URL = "https://api.pwnedpasswords.com/range/"
BREACH_URL = "https://haveibeenpwned.com/api/v3/breaches"
USER_AGENT = "PasswordAwarenessTool-StudentProject"

def http_get(url: str):
    """Returns a response from an url (text) or None if not available"""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.read().decode('utf-8')
    except urllib.error.HTTPError as e:
        print(f"the service answered with an error: {e.code}")
    except urllib.error.URLError as e:
        print(f"Connection error")
    except TimeoutError as e:
        print(f"Connection timed out")
    return None

def fetch_range(prefix):
    return http_get(PASSWORD_URL + prefix)


def fetch_breaches():
    return http_get(BREACH_URL)

def load_sample(path: str):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None

