customers = [ 
{"id": 1, "name": "Ravi", "balance": 5000, "pin": 1234, "loan_requests": []}, 
{"id": 2, "name": "Priya", "balance": 7000, "pin": 2345, "loan_requests": []}, 
{"id": 3, "name": "Suresh", "balance": 10000, "pin": 3456, "loan_requests": []} 
] 
LoanRequest =[]
# ADMIN 
def view_all_acc():
    print("ALL customers Accounts")
    for i in customers:
        print(f" ID:{i["id"]},Name:{i["name"]}, Balance:{i["balance"]}")
    print("-----------------------------")
def view_loan_request():
    print("Pending Loan Request")
    count = 0 
    for i in customers:
        for j in i["loan_requests"]:
            if j["status"] == "Pending":
                count +=1 
                print("customer Id :",i["id"])
                print("Name:",i["name"])
                print("Amount:",j["amount"])
                print("Status:",j["status"])
                print("--------------------")
        if count == 0 :
            print("No pending loan request")
def approve_loan():
    loan_id = int(input("Enter your Id "))
    for k in LoanRequest:
        if k["id"] == loan_id and k["status"]=="Pending":
            choice = input("Aprrove(A) or Reject(R)").strip().upper()
            if choice == "A":
                k["status"]=="Approved"
                print("Loan Approved")
            elif choice == "R":
                k["status"]=="Rejected"
                print("Loan Rejected")
            else:
                print("Invalid Choice")
            return
    else:
        print("Loan not found ")
while True:
    print("----Bank System")
    print("1. ADMIN")
    print("2.Customer")
    print("3. Exit")
    choice = input("Enter your choice : ")
    if choice == "1":
        while True:
            print("-----ADMIN MENU-----")
            print("1. View All acoounts")
            print("2. view Pending Loan Request")
            print("3. Approve/Reject Loan")
            print("4. BAck") 
            admin_choice = input("Select Options: ")
            if admin_choice == "1":
                view_all_acc()
            elif admin_choice=="2":
                view_loan_request()
            elif admin_choice=="3":
                approve_loan()
            elif admin_choice=="4":
                break
            else:
                print("Invalid option.")
    elif choice == "2":
        print("please wait coming in next step")
    elif choice == "3":
        print("Exiting .....Thank You")
        break 
    else:
        print("Invalid Option.")


def admin():
    pass
def customer():
    pass
def apply_Loan():
    pass
def approve_loan():
    pass 

while True:
    print("---------BANK SYSTEM------")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdrawn Money")
    print("4. Transfer Monney")
    print("5. Apply for Loan")
    print("6> View Loan Status")
    print("7. Exit")
    choice = (input("Enter Your Choice Here : "))
    if choice  == "1":
        admin()
    elif choice=="2":
        pass
    elif choice == "3" :
        pass
    elif choice == "4":
        pass 
    elif choice =="5":
        pass 
    elif choice =="6":
        pass 
    elif choice =="7":
        print("----------THANK YOU--------------- ")
        break
    else:
        print("Invalid choice please try again")


     
