import getpass
import sys
from datetime import datetime
from password_tools import generate_password, get_advice, get_pwned_count, hash_password, split_hash, parse_range_response, rate_risk
from api_client import fetch_breaches, fetch_range
from breach_tools import filter_breaches, parse_breaches

USE_SAMPLES = "--samples" in sys.argv

# 1. Display menu and get user's choice
def get_menu_choice():
    """
    Display the password generator menu
    and return the user's selection.
    """
    while True:
        print("\n===== PASSWORD AWARENESS TOOL =====")
        print("1. Check your password")
        print("2. Show newest breach")
        print("3. Show the 10 biggest breaches")
        print("4. Generate a new password")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice in ("1", "2", "3", "4", "5"):
            return int (choice)

        print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")


# 2.1 Check whether a password is valid
def is_valid_password(password):
    """Checks the input:
    - not empty
    -not only space
    -> so it's easy to test!"""
    valid_pw = bool(password.strip())
    return valid_pw


# 3. Ask user to enter a password
def get_password():
    """
    Ask the user to enter a password with hidden input
    until is_valid password is true!
    """
    while True:
        password = getpass.getpass("Enter your password: ")

        if is_valid_password(password):
            return password
        print("Invalid password. Please enter a valid password.")


# 4. Write password information to a report
def write_report(text, filename="password-report.txt"):
    """
    Write password security results to a report file.
    Does not save the actual password.
    Returns true when it has worked, false otherwise.
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(text)
            print(f"Report written to {filename}")
        return True
    except OSError:
        print("report couldn't be written to file.")
        return False


def get_breaches(sort_by, limit):
    """Load and filter the breach catalog, return list, none or error"""
    breaches = parse_breaches(fetch_breaches(USE_SAMPLES))
    if breaches is None:
        print("The breach list is not avaliable.")
        return None
    return filter_breaches(breaches, sort_by, limit)

def build_report_text(result, breaches = None):
    """Ret the report text. Never contains password or hash"""
    lines = ["Password Awareness Tool report:", datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
    if result:
        count = result["count"]
        rating = result["rating"]
        lines.append(f"Times found in Breaches: {count}")
        lines.append(f"Rating: {rating }")
        lines.append(result["advice"])
    for breach in breaches or []:
        name = breach["Name"]
        date = breach["BreachDate"]
        size = breach["PwnCount"]
        data_types = ",".join(breach.get("DataClasses", []))
        lines.append(f"Name: {name} ({date}): {size} Accounts. Datatypes: {data_types}")
    lines.append("Not found does not mean safe!")
    lines.append("Data from Have I Been Pwned (haveibeenpwned.com)")
    return "\n".join(lines)


def check_password():
    """Check the password. Return dict or None or Error"""
    password = get_password()
    prefix, suffix = split_hash(hash_password(password))
    text = fetch_range(prefix, USE_SAMPLES)
    if text is None:
        print("Password check not possible. Check your connection")
        return None
    counts = parse_range_response(text)
    if counts is None:
        print("The answer of the service could not be read")
        return None
    count = get_pwned_count(suffix, counts)
    rating = rate_risk(count)
    return {"count": count, "rating": rating, "advice": get_advice(rating)}


def main():
    """It displays the menu in a loop and calls the functions for the chosen option"""
    if USE_SAMPLES:
        print("Sample mode; using files from sample_data/")

    while True:

        choice = get_menu_choice()
        if choice == 1:
            result= check_password()
            if result:
                text = build_report_text(result)
                print (text)
                write_report(text,'password-report.txt')
        elif choice in (2,3):
            if choice == 2:
                breaches = get_breaches('newest', 1)
            else:
                breaches = get_breaches('biggest', 10)
            if breaches is None:
                pass
            elif len(breaches) == 0:
                print("No breaches found")
            else:
                text = build_report_text(None, breaches)
                print(text)
                write_report(text, 'breach-report.txt')
        elif choice == 4:
            print("your new password is:" + generate_password())
        else:
            print("Goodbye")
            break


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram ended")