import hashlib
import secrets
import string


def hash_password(password):
    """Hash a password and return its SHA256 hash"""
    password_bytes = password.encode('utf-8')
    hash_text = hashlib.sha1(password_bytes).hexdigest()
    return hash_text.upper()


def split_hash(hash_value):
    """Split a hash value into its components, prefix and suffix"""
    prefix = hash_value[:5]
    suffix = hash_value[5:]
    return prefix, suffix


def parse_range_response(text):
    """Parse the response from the API Answer"""
    if text is None or text.strip() == "":
        return None

    counts = {}
    for line in text.splitlines():
        line = line.strip()
        if ":" not in line:
            continue

        suffix, count_text = line.split(":", 1)
        if not count_text.isdigit():
            continue

        counts[suffix.upper()] = int(count_text)

    if len(counts) == 0:
        return None
    return counts

def get_pwned_count(suffix, counts):
    """Get pwned count for a given suffix in counts"""
    if suffix in counts:
        return counts[suffix]
    else:
        return 0


def rate_risk(count):
    """Rate risk score for password count"""
    if count == 0:
        return "not found"
    if count < 0:
        return "invalid"
    if count >= 1000:
        return "compromised"
    return "weak"

def get_advice(rating):
    """Get advice score for pwned password count"""
    if rating == "not found":
        return "Not found, but that does not mean safe! Please change passwords regularly!"
    if rating == "invalid":
        return "The result could not be rated."
    if rating == "compromised":
        return "Password was found in data leak. Please change your Password now. Check out our Password generator!"
    if rating == "weak":
        return "This password appeared in leaks. Please change it!"
    return "Something went wrong. Please try again."


#2.2 Checks the password on all char_types
def has_all_char_types(password):
    """Return True if password has all character types"""
    return any(c.isupper() for c in password) and any(c.islower() for c in password) and any(c.isdigit() for c in password) and any(c in string.punctuation for c in password)

#5. generate a password (secure and random)
def generate_password(length = 16):
    """Generate a password with random characters that is safe"""
    if length < 16:
        raise ValueError("Password is too short (at least 16 characters)")
    characters = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = "".join(secrets.choice(characters) for _ in range(length))
        if has_all_char_types(password):
            return password

