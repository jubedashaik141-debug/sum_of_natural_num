from datetime import datetime

class Bank:
     def __init__(self,bank_name):
         self.bank_name=bank_name
         self.accounts={}
         self.transactions=[]

#create a new customer account
     def create_account(self,acc_no,name,balance=0):
         if acc_no is self.accounts:
             print("Account already exists")
             return

         if balance < 0:
             print("Initial balance cannot be nagative")
             return
            self.accounts[acc_no]={
            "name": name,
            "balance":balance
        }

        print("Account created successfully!")
        self.add_transaction(
            acc_no,"Account created",balance
            )


#display account details
        def display account(self.acc_no):
            if acc_no not in self.accounts:
                print("Account not found")
                return

            account = self.accounts[acc_no]

            print("\nAccount Details")
            print("-----------------------")
            print("Bank Name",self.bank_name)
            print("Account number",acc_no)
            print("Customer Name",account["name"])
            print("Balace Rs.",account["balance"])

        def chaeck_balance(self.acc_no):
            if acc_no not in self.accounts:
                print("Account is not found")
                return

            print("Available blance: Rs",self.account [acc_no]["balance"])
        bank=Bank("SBI bank")    


#main Programme
            
            
bank=bank("SBI Bank")

while True:
    print("\n===========BANK MANAGEMENT SYSTEM===============")
    print("1.  Create Account")
    print("2.  Check balance")
    print("3.  Display Account Details")
    print("4.  Exit")


    choice = input("Enter your choice:")

    if choice=="1":
        acc_no = input("Enter account number:")
        name=input("Enter a  customer name")

        try:
            balance=float("Enter initial balance:")
            bank.create_account(acc_no,name,balance)
        except ValueError:
            print("Invalid Balance")

        elif choice=="2":
            acc_no=input("Enter account number:")
            bank.check_balance(acc_no)

       elif choice=="3":
           acc_no=input("Enput account number:")
           bank.display_account(acc_no)

      elif choice=="4":
          print("thank you for using national bank!")

     else:
         print("Invalid choice! please try.")
        
