import getpass

# 1. Display menu and get user's choice
def get_menu_choice():
    """
    Display the password generator menu
    and return the user's selection.
    """
    while True:
        print("\n===== PASSWORD SECURITY GENERATOR =====")
        print("1. Check your password")
        print("2. Show newest branch")
        print("3. Show the 10 biggest breaches")
        print("4. Generate a new password password")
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
    until is_valid password is ture!
    """
    while True:
        password = getpass.getpass("Enter your password: ")

        if is_valid_password(password):
            return password
        print("Invalid password. Please enter a valid password.")


# 4. Write password information to a report
def write_report(text, filename="password_report.txt"):
    """
    Write password security results to a report file.
    Does not save the actual password.
    Retruns true when it has worked, false otherwise.
    """
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(text)
        return True
    except OSError:
        print("report couldn't be written to file.")
        return False

def main():
    """It displays the menu in a loop and calls the functions for the chosen option"""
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
            if breaches:
                text = build_report_text(breaches)
                print (text)
                write_report(breaches,'breach-report.txt')
        elif choice == 4:
            print(f"your new password is" + generate_password())
        else:
            print("Goodbye")
            break


if __name__ == '__main__':
    main()