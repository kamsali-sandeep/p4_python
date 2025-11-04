students = []
def add_student():
    if len(students) >=8:
        print("maximum limit of 8 reached")
        return 
    id = input("Enter your student_id: ")
    name = input("Enter student name: ")
    course = input("Enter Course(Cs/ECE/IT/MECH/CIVIL). ").upper()
    marks = input("Enter Marks: ")
    available_course = ['CS','ECE','IT','MECH','CIVIL']
    if course in available_course:
        if marks.isdigit():
            marks = int(marks)
            student = {'ID':id,'Name': name,'course':course,'marks':marks}
            students.append(student)
            print(f"student{name} added successfully!")
        else:
            print("marks should be number")
    else:
        print("Please enter a valid course name.")
    
    
def view_student():
    if len(students)==0 :
        print("No students found" )
    else:
        print("======students list=====")
        for i in students:
            print(f"{i['id']}   {i['name']}   {i['course']}     {i['marks']}")

def search_student():
    if len(students) == 0 :
        print("No students to search")
        return 
    search=input("Enter student ID or Name to search: ")
    
    for j in students:
        if j['ID'] == search or j['name'].lower() == search.lower():
            print("student Found")
            print(f"ID:{j['ID']}")
            print(f"Name: {j['Name']}")
            print(f"course: {j['course']}")
            print(f"Marks: {j['marks']}")
            
            break
    else:
        print("student not found")

def update_student():
    if len(students)==0:
        print("No students to update")
        return 
    stu_id = input("Enter student ID to update")
    for k in students:
        if k['ID'] == stu_id:
            print(f"students Found: {k['name']}")
            print("1. Update course")
            print("2. Update Marks")
            choice = input("Enter your choiec (1 or 2): ")
            if choice == "1":
                new_course = input("enter new course: ")
                available_course = ['CS','ECE','IT','MECH','CIVIL']
                if new_course in available_course:
                    k['course'] = new_course
                    print("course updated successfully")
                else:
                    print("Invalid course name")
            elif choice =='2':
                new_marks = input("Enter new marks: ")
                if new_marks.isdigit():
                    k['marks'] = float(new_marks)
                    print("marks updated")
            else:
                print("Invalid choice.")
            break
    else:
        print("Student not found")
def delete_student():
    if not students:
        print("No students to delete")
        return 
    stu_id = input("Enter a student: ")
    for L in students:
        if L['id'] == stu_id:
            students.remove(L)
            print(f"student{L['name']} deleted success")
            break
    else:
        print("student not found ")


def Exit():
    pass 
while True:
    print("========Student Management System")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        add_student()
    elif choice =='2':
        view_student()
    elif choice =='3':
        search_student()
    elif choice =='4':
        update_student()
    elif choice == '5':
        update_student()
    elif choice =='6':
        print("Thank you.........")
        break
    else:
        print("Invalid choice please try again(1-6).....")
