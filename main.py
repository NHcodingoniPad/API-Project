import secrets
import string


# 1. Check whether a password is valid
def is_valid_password(password):
    """
    Check whether a password meets basic security requirements.

    Requirements:
    - At least 8 characters
    - Contains an uppercase letter
    - Contains a lowercase letter
    - Contains a number
    - Contains a special character
    """
    if len(password) < 8:
        return False

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_special = any(char in string.punctuation for char in password)

    return has_upper and has_lower and has_digit and has_special


# 2. Display menu and get user's choice
def get_menu_choice():
    """
    Display the password generator menu
    and return the user's selection.
    """
    print("\n===== PASSWORD SECURITY GENERATOR =====")
    print("1. Generate a password")
    print("2. Enter your own password")
    print("3. Exit")

    while True:
        choice = input("Enter your choice (1-3): ").strip()

        if choice in ["1", "2", "3"]:
            return choice

        print("Invalid choice. Please enter 1, 2, or 3.")


# 3. Ask user to enter a password
def get_password():
    """
    Ask the user to enter a password
    and check whether it is valid.
    """
    while True:
        password = input("Enter your password: ")

        if is_valid_password(password):
            print("Your password meets the security requirements!")
            return password

        print("Password is not strong enough.")
        print("Requirements: 8+ characters, uppercase, lowercase,")
        print("a number, and a special character.")


# 4. Generate a secure random password
def generate_password(length=12):
    """
    Generate a secure random password using the secrets module.
    The password includes uppercase, lowercase, numbers,
    and special characters.
    """
    if length < 8:
        raise ValueError("Password length must be at least 8.")

    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    while True:
        password = ''.join(
            secrets.choice(characters) for _ in range(length)
        )

        if is_valid_password(password):
            return password


# 5. Write password information to a report
def write_report(password, filename="password_report.txt"):
    """
    Write password security results to a report file.

    Does not save the actual password.
    """
    valid = is_valid_password(password)

    with open(filename, "a", encoding="utf-8") as file:
        file.write("Password Security Report\n")
        file.write("------------------------\n")
        file.write(f"Password Length: {len(password)}\n")
        file.write(f"Valid Password: {valid}\n")
        file.write("\n")

    print("Report successfully saved!")


# Main program
def main():
    """
    Run the password security generator program.
    """
    while True:
        choice = get_menu_choice()

        if choice == "1":
            length_input = input(
                "Enter desired password length (8 or more): "
            )

            try:
                length = int(length_input)
                password = generate_password(length)

                print("Generated Password:", password)
                write_report(password)

            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            password = get_password()
            write_report(password)

        elif choice == "3":
            print("Thank you for using the Password Generator!")
            break


if __name__ == "__main__":
    main()
