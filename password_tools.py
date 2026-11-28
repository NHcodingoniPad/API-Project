import secrets
import string

#2.2 Checks the password on all char_types
def has_all_char_types(password):
    """Return True if password has all character types"""
    return any(c.siupper() for c in password) and any(c.islower() for c in password) and any(c.isdigit() for c in password) and any(c in string.punctuation for c in password)

#5. generate a password (secure and random)
def generate_password(length = 16):
    if length < 16:
        raise ValueError("Password is too short (at least 16 characters)")
    characters = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = "".join(secrets.choice(characters) for _ in range(length))
        if has_all_char_types(password):
            return password