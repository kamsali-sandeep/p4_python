import mysql.connector

# -----------------------------------
#   MYSQL CONNECTION
# -----------------------------------
db_connection = mysql.connector.connect(
    host="61r_pdbc",
    user="root",
    password="Admin@1234",
    database="61r"       # <-- CHANGE THIS to your real DB name
)

curObject = db_connection.cursor()
print("DB connected successfully!")


# -----------------------------------
#   STUDENT OPERATIONS
# -----------------------------------
def get_student():
    wantedStu = input("Enter student name: ").strip().lower()
    curObject.execute("SELECT * FROM students WHERE s_name=%s", (wantedStu,))
    data = curObject.fetchone()
    print(data if data else "Student not found!")


def add_student():
    s_id = input("Enter id: ")
    s_name = input("Enter name: ").strip().lower()
    s_age = int(input("Enter age: "))
    s_year = int(input("Enter year: "))
    s_branch = input("Enter branch: ").strip().lower()

    query = "INSERT INTO students (s_id, s_name, s_age, s_year, s_branch) VALUES (%s,%s,%s,%s,%s)"
    curObject.execute(query, (s_id, s_name, s_age, s_year, s_branch))
    db_connection.commit()
    print("Student added successfully!")


def update_student():
    updatingSTuId = input("Enter student ID to update: ")

    query = "UPDATE students SET s_age=%s, s_branch=%s WHERE s_id=%s"
    curObject.execute(query, (29, "ece", updatingSTuId))
    db_connection.commit()

    print("Student details updated successfully!")


def delete_student():
    deletingID = input("Enter ID to delete: ")
    deletingName = input("Enter name to delete: ").strip().lower()

    query = "DELETE FROM students WHERE s_id=%s AND s_name=%s"
    curObject.execute(query, (deletingID, deletingName))
    db_connection.commit()

    if curObject.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("No student found with given ID & name!")


# -----------------------------------
#   TASKS / RECORDINGS
# -----------------------------------
def upload_task():
    t_id = int(input("Enter task ID: "))
    t_topic = input("Enter topic: ").strip()
    t_file = input("Enter drive link: ").strip()
    t_date = input("Enter task date: ")

    query = "INSERT INTO tasks (t_id, t_topic, t_file, t_date) VALUES (%s,%s,%s,%s)"
    curObject.execute(query, (t_id, t_topic, t_file, t_date))
    db_connection.commit()

    print("Task added successfully!")


def upload_recording():
    r_id = int(input("Enter recording ID: "))
    r_topic = input("Enter topic: ")
    r_file = input("Enter link: ")
    r_date = input("Enter date: ")

    query = "INSERT INTO recordings (r_id, r_topic, r_file, r_date) VALUES (%s,%s,%s,%s)"
    curObject.execute(query, (r_id, r_topic, r_file, r_date))
    db_connection.commit()

    print("Recording added successfully!")


def get_tasks():
    curObject.execute("SELECT * FROM tasks")
    print(curObject.fetchall())


def get_recordings():
    curObject.execute("SELECT * FROM recordings")
    print(curObject.fetchall())


# -----------------------------------
#   TASK BY STUDENTS
# -----------------------------------
def upload_taskByStu():
    sid = int(input("Enter student ID: "))
    tid = int(input("Enter task ID: "))
    link = input("Paste drive link: ")

    query = "INSERT INTO tasksByStudents (s_id, t_id, t_file) VALUES (%s,%s,%s)"
    curObject.execute(query, (sid, tid, link))
    db_connection.commit()

    print("Task uploaded successfully!")


def getTasksPerStudent():
    sid = int(input("Enter student ID: "))

    query = """
        SELECT students.s_id, tasksByStudents.t_id, tasksByStudents.t_file
        FROM students 
        JOIN tasksByStudents ON students.s_id = tasksByStudents.s_id
        WHERE students.s_id=%s
    """
    curObject.execute(query, (sid,))
    print(curObject.fetchall())


# -----------------------------------
#   MAIN MENU
# -----------------------------------
while True:
    print("\nChoose your role:")
    print("1. Admin")
    print("2. Student")

    role = input("Enter 1 or 2: ")

    if role == "2":
        print("\nStudent Menu:")
        print("1. Get Tasks")
        print("2. Get Recordings")
        print("3. Upload Task")

        op = input("Choose option: ")

        if op == "1":
            get_tasks()
        elif op == "2":
            get_recordings()
        elif op == "3":
            upload_taskByStu()
        else:
            print("Invalid option!")

    elif role == "1":
        print("\nAdmin Menu:")
        print("1. Add Student")
        print("2. Get Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Add Task")
        print("6. Upload Recording")
        print("7. Get Student Tasks")

        op = input("Choose option: ")

        if op == "1":
            add_student()
        elif op == "2":
            get_student()
        elif op == "3":
            update_student()
        elif op == "4":
            delete_student()
        elif op == "5":
            upload_task()
        elif op == "6":
            upload_recording()
        elif op == "7":
            getTasksPerStudent()
        else:
            print("Invalid option!")

    else:
        print("Invalid input!")

        
print(5+2)
