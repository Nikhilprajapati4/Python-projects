import json
import os

from Bank import Bank

class Transaction(Bank):

    # 2. Deposit money
    def deposit(self, account_no, amount):

        data = self.load_accounts()
        account_no = str(account_no)

        if account_no not in data:
            print("Account not found!")
            return

        if amount <= 0:
            print("Enter a valid deposit amount!")
            return

        data[account_no]["Balance"] += amount

        self.save_accounts(data)

        print("Deposit successful!")
        print("New Balance:", data[account_no]["Balance"])

    # 3. Withdraw money
    def withdraw(self, account_no, amount):

        data = self.load_accounts()
        account_no = str(account_no)

        if account_no not in data:
            print("Account not found!")
            return

        if amount <= 0:
            print("Enter a valid withdrawal amount!")
            return

        if amount > data[account_no]["Balance"]:
            print("Insufficient balance!")
            return

        data[account_no]["Balance"] -= amount

        self.save_accounts(data)

        print("Withdrawal successful!")
        print("Remaining Balance:", data[account_no]["Balance"])
