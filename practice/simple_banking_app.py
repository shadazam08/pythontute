balance = 0.0
kyc_document = {}

def check_balance():
    print(f"Your current balance is {balance}")
    print("=" * 40)

def deposit(amount):
    global balance
    if amount  > 0:
        balance += amount
    else:
        print("Deposit only Positive Amount Try again!!")
        print("=" * 40)

def withdraw(amount):
    global balance
    if amount > 0:
        if balance < amount:
            print("You don't have insufficient balance")
            print(f"Your current balance is {balance}")
            print("=" * 40)
        else:
            balance -= amount
    else:
        print("Withdraw only Positive Amount Try again!!")
        print("=" * 40)

def update_kyc(docs):
    global kyc_document
    kyc_document.update(docs)
    
    
def check_kyc():
    if len(kyc_document) == 0:
        print("KYC not Done")
        print("=" * 40)
    else:
        for doc in kyc_document:
            print(f"{doc}: {kyc_document[doc]}")
        print("=" * 40)
        
        

if __name__ == "__main__":
    print("=" * 40)
    print("Welcome to the Banking App")
    print("=" * 40)
    print()
    while True:
        print("1. Check your balance")
        print("2. Deposit an amount")
        print("3. Withdraw an amount")
        print("4. Check KYC")
        print("5. Update KYC")
        print("6. Quit")
        print("=" * 40)
        choice = input("Enter your choice(1-6): ")
        if choice.isdigit():
            if int(choice) == 1:
                check_balance()
            elif int(choice) == 2:
                amt = float(input("Enter the amount to deposit: "))
                deposit(amt)
                print(f"Amount {amt} deposited successfully")
                print("=" * 40)
            elif int(choice) == 3:
                amt = float(input("Enter the amount to withdraw: "))
                withdraw(amt)
                print(f"Amount {amt} withdrawn successfully")
                print("=" * 40)
            elif int(choice) == 4:
                check_kyc()
            elif int(choice) == 5:
                kyc_docs = {}
                n_documents = int(input("Enter the number documents "
                                      "you "
                                  "want to add : "))
                for i in range(n_documents):
                    key = input("Enter the key for document: ")
                    value = input("Enter the value for document: ")
                    kyc_docs[key] = value
                update_kyc(kyc_docs)
                print("KYC updated successfully")
                print("=" * 40)
            elif int(choice) == 6:
                break
            else:
                print("Invalid choice!! Try again")
                print("=" * 40)
        else:
            print("Error! Only numbers are allowed. Try again.")
            print("=" * 40)
    print()
    print("Thank you for banking with us!")
