class accounts :
    def __init__(self,name,balance,pin=1234):
        self.name = name 
        self.balance = balance 
        self._pin = pin 
    def display_info(self):
        print("----- Savings Account -----")
        print(f"Account Holder Name: {self.name}")
        print(f"Initial Balance: ₹{self.balance}")
        print(f"PIN Number: {self.pin}")
class Business_accounts:
    def __init__(self,business_name,balance):
        self.business_name = business_name
        self.balance = balance
    def display_info(self):
        print("----- Business Account -----")
        print(f"Business Name: {self.business_name}")
        print(f"Initial Balance: ₹{self.balance}")

class savings_accounts:
    def __init__(self,name,pin,balance):
        self.name = name 
        self.pin = pin 
        self.balance = balance
        self.active = True
    def check_balance(self,entered_pin):
        if not self.active :
            print("account dosent open please try again")
            return
        entered_pin=int(input("enter your pin:-"))
        if entered_pin == self.pin :
            print("pin number is sucessfully")
            print(f"available balance is: {self.balance}")
        else:
            print("wrong password ! please try again!") 
    def freeze_account(self):
        self.active = False 
        print("your account is freeze!")   
    def withdraw(self,entered_pin,amount):
        print(f"{amount}")
        if not self.active:
            print("proceesing failed account doesnt open")
        if entered_pin!=self.pin:
            print("incorrect pin")
        elif amount > self.balance:
            print("insufficient balance")
            return
        elif amount > self.daily_limit:
            print("failed-------")

        self.balance-=amount 
        print(f"withdrawl succefully {amount}.")
        print(f"remaing_balance{self.balance}")
    def deposit(self,amount,pin,):
        self.entered_amount = amount
        self.pin= pin
        if pin !=self.pin :
            print("transcation failed")
            return 
        elif amount<=0:
            print("transaction failed! deposit must greater than zero")
            return
        self.balance +=amount
        print(f"deposit amount {amount}")
        print(f"new balance : {self.balance}")

    def request_atm_card(self):
        print("ATM card request")
        if self.atm_requested:
            print("ATM card request already submitted ")
            return
        self.atm_requested =True
        print("ATM card request approved succesfully")
    def cheque_book(self):
        print("======= cheque book request====")
        if self.cheque_requested:
            print(" Cheque book request already submitted. Please wait for delivery.")
            return

       
        self.cheque_requested = True
        print(" Cheque Book request approved successfully.")
        print(" Your cheque book will be delivered within 5 business days.")

accounts1 = savings_accounts("sandeep",10000,1234)
accounts1.check_balance(1234)
accounts1.deposit(1234,2000)
accounts1.request_atm_card()
accounts1.cheque_book()

# accounts1.withdraw(1234,3000)

       
        
    
    
        
        