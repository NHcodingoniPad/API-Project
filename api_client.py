"""Here are all the functions related to the API communication"""
import urllib.request
import urllib.error

PASSWORD_URL = "https://api.pwnedpasswords.com/range/"
BREACH_URL = "https://haveibeenpwned.com/api/v3/breaches"
USER_AGENT = "PasswordAwarenessTool-StudentProject"
SAMPLE_DIR = "sample_data/"

def http_get(url: str):
    """Returns a response from an url (text) or None if not available"""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.read().decode('utf-8')
    except urllib.error.HTTPError as e:
        print(f"The service answered with an error: {e.code}")
        if e.code == 429:
            print("Too Many Requests, please try again later")
    except urllib.error.URLError:
        print("Connection error, no connection to the service. Are you online?")
    except TimeoutError:
        print(f"The service did not respond in time")
    return None

def fetch_range(prefix, use_samples= False, sample_file="range_sample.txt"):
    """Return the range text from the API, or from a sample file in sample mode"""
    if use_samples:
        return load_sample(SAMPLE_DIR + sample_file)
    return http_get(PASSWORD_URL + prefix)


def fetch_breaches(use_samples= False, sample_file="breaches_ok.json"):
    """Return the breach catalog text from the API, or from a sample file in sample mode"""
    if use_samples:
        return load_sample(SAMPLE_DIR + sample_file)
    return http_get(BREACH_URL)

def load_sample(path: str):
    """Loads a sample from the breach catalog if there is one"""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None

