import json
import os

class Bank:

    FILE_NAME = "Bank Accounts.json"

    # Read accounts from JSON
    def load_accounts(self):
        if not os.path.exists(self.FILE_NAME):
            return {}

        if os.path.getsize(self.FILE_NAME) == 0:
            return {}

        with open(self.FILE_NAME, "r") as file:
            return json.load(file)

    # Save accounts into JSON
    def save_accounts(self, data):
        with open(self.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    # 1. Open new account
    def open_account(self, account_no, name, father_name,
                     age, address, phone_number):

        data = self.load_accounts()

        account_no = str(account_no)

        if account_no in data:
            print("Account number already exists!")
            return

        account_data = {
            "Account Number": account_no,
            "Name": name,
            "Father Name": father_name,
            "Age": age,
            "Address": address,
            "Phone Number": phone_number,
            "Balance": 0
        }

        data[account_no] = account_data

        self.save_accounts(data)

        print("Account opened successfully!")
        print("Account Number:", account_no)

# 4. Check balance
    def check_balance(self, account_no):

        data = self.load_accounts()
        account_no = str(account_no)

        if account_no not in data:
            print("Account not found!")
            return

        print("Account Holder:", data[account_no]["Name"])
        print("Balance:", data[account_no]["Balance"])

    # 5. Display account details
    def account_details(self, account_no):

        data = self.load_accounts()
        account_no = str(account_no)

        if account_no not in data:
            print("Account not found!")
            return

        for key, value in data[account_no].items():
            print(f"{key}: {value}")

    # 6. Display all accounts
    def display_accounts(self):

        data = self.load_accounts()

        if not data:
            print("No accounts available!")
            return

        for account_no, details in data.items():
            print("\nAccount Number:", account_no)
            print("Name:", details["Name"])
            print("Balance:", details["Balance"])
