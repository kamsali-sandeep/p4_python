
    

class parentclass:
    def __init__(self,father_name ,father_age):
        self.father_name = father_name 
        self.father_age = father_age 
    def family_details(first)  :
        return (f"{first.father_name} is {first.father_age} years old")
    

class subclass(parentclass):
    pass
obj1 = subclass('KAMSALIMURTHI', 50)
print(obj1.family_details())


