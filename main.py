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