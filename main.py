
import csv

def get_account(csv_file, username_finder):
    with open(csv_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Username"] == username_finder:
                return row

    return None

account = get_account("Breached_Accounts.csv", input("Please Enter Your Username: "))

if account:
    print(
        f"Retrieved Account Username: {account['Username']}, \n"
        f"Password: {account['Password']}\n"
        "Password compromised please change your password as soon as possible."
    )
else:
    print("No breaches detected on this account.")
