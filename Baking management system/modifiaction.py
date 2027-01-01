import json
import os
from Bank import Bank 
class ModifyAccountDetails(Bank) :
    

    def modify_account_details(self, account_no):

        data = self.load_accounts()
        account_no = str(account_no)

        if account_no not in data:
            print("No account exists")
            return

        details = data[account_no]

        print("\nAccount Number:", account_no)
        print("Name:", details["Name"])
        print("Father Name:", details["Father Name"])
        print("Address:", details["Address"])
        print("Phone Number:", details["Phone Number"])

        choice = int(input("What do you want to change? "))

        if choice == 1 :
            details["Name"] = input("Enter new name:  ")

        elif choice == 2:
            details["Father Name"] = input("Enter new father name: ")

        elif choice == 3:
            details["Address"] = input("Enter new address: ")

        elif choice == 3:
            details["Phone Number"] = input("Enter new phone number: ")

        else:
            print("Invalid choice")
            return
        self.save_accounts(data)


