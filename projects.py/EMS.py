Employees = []
def add_employee():
    
    if len(Employees) >=8:
        print("Cannot add more Employees.Restrict maximum employees to 8 only ")
        return
    Emp_id = input("Enter your Id : ")
    Emp_Name = input("Enter your Name: ")
    Emp_Department = input("Enter your Dep: ")
    Emp_role = input("Enter your Role : ")
    
    salary = int(input("Emp_salary: "))
    employee={
        "id" :  Emp_id,
        "Name": Emp_Name,
        "Department":Emp_Department,
        "Role":Emp_role,
        "salary":salary
    }
    Employees.append(employee)
    print(f"Employee {Emp_Name} added susscesfully")

def view_employees():
    if not (Employees):
        print("No Employees Found")
        return
    print("======Employee List")
    count = 1 
    for i in Employees:
        print(f"Employees{count}")
        print(f"id:{i["id"]}")
        print(f"Name:{i["Name"]}")
        print(f"Department:{i["Department"]}")
        print(f"Role:{i["Role"]}")
        print(f"salary:{i["salary"]}")
        count = count + 1
    print("----------------------")

def search_employee():
    if len(Employees)==0:
        print("No Employees Found to search")
        return 
    search = input("Enter Employee ID or NAME: ").lower()
    is_employee = False 
    for j in Employees:
        if j["id"] == search or j["name"].lower() == search:
            print("EMPLOYEES FOUND")
            print(f"ID:{j["id"]}")
            print(f"NAME:{j["name"]}")
            print(f"DEPARTMENT:{j["department"]}")
            print(f"ROLE:{j["role"]}")
            print(f"SALARY:{j["salary"]}")
            is_employee = True 
            break
    if not is_employee:
            print("Employees Not found")
def update_employee():
    if len(Employees) == 0 :
        print("No employees is_Employee to update")
        return 
    print("\--Update Employee")
    Emp_id = input("Enter Employee ID to Update")
    for k in Employees:
        if k["id"] == Emp_id:
            print(f"Employee found : {k["name"]}")
            print("1. Update Department")
            print("2. Update Role")
            print("3.Update salary")
            choice = input("Enter your choice (1-3): ")
            if choice =="1":
                new_dept = input("Enter new Department: ")
                k["department"] = new_dept 
                print("Department update sucessfully")
            elif choice == "2" :
                new_role = input("Enter your Role")
                k["role"] = new_role 
                print("role updated sucessfully")
            elif choice == "3":
                new_salary = input("enter new salary")
                k["salary"] =float(new_salary) 
                print("salary updated successfully")
            else:
                print("Invalid choice.........")
    else:
        print("Employees not found")


def delete_employee():
    if len(Employees) == 0 :
        print("No employees is_employee to delete")
        return
    print("Delete Employee Id to delete")
    Emp_ID = input("Enter Mployee_Id to delete: ")
    for L in Employees :
        if L["id"] == Emp_ID:
            Employees.remove(L)
            print(f"Employee with Id {Emp_ID} deleted successfully!")
            return
    else:
        print("Employees Not Found")
def exit():
    print("Exit Employee Management System")
while True :
    print("----------------Employee Management System--------------------")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit Employee")
    
    choice = input("Enter Your Choices(1-6) : ")
    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        update_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        exit()
        break 
    else:
        print("Invalid choice! please Enter---")


