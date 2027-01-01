from Bank import Bank
from modifiaction import ModifyAccountDetails
from Transaction import Transaction

choices = int(input("Enter your choice: \n1. Open new account\n2. Deposit money\n3. Withdraw money\n4. Check balance\n5. Modify account details\n"))

if choices == 1:
    bank = Bank()
    account_no = input("Enter your account number: ")
    name = input("Enter your name: ")
    father_name = input("Enter your father's name: ")
    age = int(input("Enter your age: "))
    address = input("Enter your address: ")
    phone_number = input("Enter your phone number: ")

    bank.open_account(account_no, name, father_name, age, address, phone_number)

if choices == 2:
    transaction = Transaction()
    account_no = input("Enter your account number: ")
    amount = float(input("Enter the amount to deposit: "))
    transaction.deposit(account_no, amount)


if choices == 3:
    transaction = Transaction()
    account_no = input("Enter your account number: ")
    amount = float(input("Enter the amount to withdraw: "))
    transaction.withdraw(account_no, amount)

if choices == 4:
    bank = Bank()
    account_no = input("Enter your account number: ")
    bank.check_balance(account_no)

if choices == 5:
    modify_account = ModifyAccountDetails()
    account_no = input("Enter your account number: ")
    modify_account.modify_account_details(account_no)

if choices not in [1, 2, 3, 4, 5]:
    print("Invalid choice!")