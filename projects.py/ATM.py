accounts = [
        {"name": "Ravi", "balance": 5000, "pin": 1234, "transactions": []}, 
        {"name": "Priya", "balance": 7000, "pin": 2345, "transactions": []}, 
        {"name": "Suresh", "balance": 10000, "pin": 3456, "transactions": []}, 
        {"name": "Anita", "balance": 3000, "pin": 4567, "transactions": []}, 
        {"name": "Kiran", "balance": 8500, "pin": 5678, "transactions": []}, 
        {"name": "Meena", "balance": 12000, "pin": 6789, "transactions": []}, 
        {"name": "Vamsi", "balance": 4500, "pin": 7890, "transactions": []}, 
        {"name": "Rohit", "balance": 6000, "pin": 8901, "transactions": []},
        {"name": "Sonia", "balance": 9000, "pin": 9012, "transactions": []}, 
        {"name": "Neha", "balance": 11000, "pin": 1122, "transactions": []}
            ]
def check_balance(name , pin):
    for i in accounts:
        if i ["name"] == name and i ["pin"]==pin:
            print(f"Your Present Balance is {i["balance"]}")
            return
    else:
        print("Invalid please enter your name and pin")

def deposit(name,pin,amount):
    for j in accounts:
        if j["name"] == name and j["pin"] == pin :
            j["balance"] += amount
            j["transactions"].append(f"deposited {amount}")
            print(f"your amount is sucessfully deposited: {amount}")
            print(f"your current balance is {j['balance']}")
            return
    else:
        print("Invalid deposited name and PIn ")

def withdraw(name , pin,amount):
    for k in accounts:
        if k["name"] == name and k["pin"] == pin :
            if amount <= k["balance"]:
                k["balance"] -= amount
                k["transactions"].append(f"withdraw {amount}")
                print(f"your amount is sucessfully withdrawn: {amount}")
                print(f"your current balance is {k['balance']}")
            else:
                print("Insufficient Balance")
            return
    else:
        print("Invalid withdrawn name and PIn")
def transcation_History(name,pin):
    for l in accounts:
        if l["name"] == name and l["pin"] == pin:
            if l["transactions"]:
                print(f"\nTransaction History for {name}:")
                for txn in l["transactions"]:
                    print(txn)
            else:
                print("No transactions yet.")
            return
    print("Invalid name or PIN.")
while True:
    print("-----ATM MACHINE -------")
    print("1. Check Balance")
    print("2. deposit")
    print("3. withdraw")
    print("4. Transcation History")
    print("5. EXIT")
    
    choice = input("Enter your option(1-4): ")
    if choice=="1":
        name = input("Enter Your Name Please: ")
        pin = int(input("Enter you pin : ")) 
        check_balance(name,pin)
    elif choice == "2":
        name = input("Enter your Name : ")
        pin = (input("Enter your pin Here: "))
        amount = (input("Enter your deposit "))
        if pin.isdigit() and amount.isdigit():
            pin = int(pin)
            amount = int(amount)
            if amount < 0 :
                print("deposit amount must be positive ")
            else:
                deposit(name,pin ,amount)
        else:
            print("Invalid amount , Please Enter a amount")
  
    elif choice == "3":
        name = input("Enter your Name : ")
        pin = (input("Enter your pin Here: "))
        amount = (input("Enter your withdrwan_amount: "))
        if pin.isdigit() and amount.isdigit():
            pin = int(pin)
            amount = int(amount)
            if amount <=0 :
                print("withdrawn amount must be positive ")
            else:
                withdraw(name,pin ,amount)
        else:
            print("Invalid withdrawn_amount , Please Enter a amount")

    elif choice == "4":
        name = input("Enter your name : ")
        pin = int(input("Enter your pin : "))
        transcation_History(name,pin)
        
    elif choice =="5":
        print("Thank you for using ATM")
        break
    else:
        print("Invalid Choice . Please Try Agian")