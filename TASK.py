class savings_account:
    def __init__(self, name , balance,pin):
        self. name = name 
        self.balance = balance 
        self. pin = pin 
        self.active = True
    def check_balance(account,entered_pin):
        if entered_pin != account.pin:
            print("Incorret pin")
        elif not account.active:
            print("your acc is inactive")
        print(f"account_Holder:{account.name}")
        print("f Current  Balance{account.balance}")
class BusinessAcc:
    def __init__(self,business_name,balance):
        self.business_name = business_name
        self.balance = balance 

       
