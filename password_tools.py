import hashlib
import secrets
import string


def hash_password(password):
    password_bytes = password.encode('utf-8')
    hash_text = hashlib.sha1(password_bytes).hexdigest()
    return hash_text.upper()


def split_hash(hash_value):
    prefix = hash_value[:5]
    suffix = hash_value[5:]
    return prefix, suffix


def parse_range_response(text):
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
    if suffix in counts:
        return counts[suffix]
    else:
        return 0


def rate_risk(count):
    if count == 0:
        return "not found"
    if count < 0:
        return "invalid"
    if count >= 1000:
        return "compromised"
    return "weak"

def get_advice(rating):
    if rating == "not found":
        return "Not found but not found does not mean safe! Please change Passwords regularily!"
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

#test:
#if __name__ == "__main__":
  #  test_password = "password"

   # full_hash = hash_password(test_password)
   # print("1. Hash:  ", full_hash)

   # prefix, suffix = split_hash(full_hash)
   # print("2. Prefix:", prefix, )
   # print("   Suffix:", suffix, "(stays here)")

   # fake_answer = "1E4C9B93F3F0682250B6CF8331B7EE68FD8:3861493\n0018A45C4D1DEF81644B54AB7F969B88D65:10"
   # counts = parse_range_response(fake_answer)
   # print("3. Dictionary:", counts)

  #  count = get_pwned_count(suffix, counts)
   # print("4. Count: ", count)

   # rating = rate_risk(count)
   # print("5. Rating:", rating)

   # print("6. Advice:", get_advice(rating))
