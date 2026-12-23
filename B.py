
from datetime import datetime

class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}
        self.transactions = []

    def add_transaction(self, acc_no, transaction_type, amount):
        self.transactions.append({
            "account": acc_no,
            "type": transaction_type,
            "amount": amount,
            "date": datetime.now()
        })

    def create_account(self, acc_no, name, balance=0):
        if acc_no in self.accounts:
            print("Account already exists!")
            return

        if balance < 0:
            print("Initial balance cannot be negative!")
            return

        self.accounts[acc_no] = {
            "name": name,
            "balance": balance
        }

        print("Account created successfully!")

        self.add_transaction(
            acc_no, "Account Creation", balance
        )

    def display_account(self, acc_no):
        if acc_no not in self.accounts:
            print("Account not found!")
            return

        account = self.accounts[acc_no]

        print("\nAccount Details")
        print("--------------------")
        print("Bank Name:", self.bank_name)
        print("Account Number:", acc_no)
        print("Customer Name:", account["name"])
        print("Balance: Rs.", account["balance"])

    def check_balance(self, acc_no):
        if acc_no not in self.accounts:
            print("Account not found!")
            return

        print("Available Balance: Rs.",
              self.accounts[acc_no]["balance"])


bank = Bank("ABC National Bank")

while True:
    print("\n========= BANK MANAGEMENT SYSTEM ==========")
    print("1. Create Account")
    print("2. Check Balance")
    print("3. Display Account Details")
    print("4. EXIT")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter Account Number: ")
        name = input("Enter Customer Name: ")

        try:
            balance = float(input("Enter initial balance: "))
            bank.create_account(acc_no, name, balance)
        except ValueError:
            print("Invalid balance!")

    elif choice == "2":
        acc_no = input("Enter account number: ")
        bank.check_balance(acc_no)

    elif choice == "3":
        acc_no = input("Enter account number: ")
        bank.display_account(acc_no)

    elif choice == "4":
        print("Thank you for using National Bank!")
        break

    else:
        print("Invalid choice! Please try again.")
