import mysql.connector
db = mysql.connector.connect(
    host = "localhost",
    user = "root",
    database ="61r_pdbc",
    password = "Admin@1234"
)

# print(db , "db connection sucess!")
# print(mysql)

curObject = db.cursor()
# print(curObject)

def add_student():
    s_id = input("Enter id here:--")
    s_name = input("Enter your name:---").strip().lower()
    s_age = int(input("Enter your age:---"))
    s_year =int(input("Enter year name:----"))
    s_branch = input("Enter branch name:----").strip().lower()
    print(s_name)


while True :
    print("choose below options!!!")
    print("1. add student ")
    print("2. Get student ")
    print("3. update student ")
    print("4. Delete student ")

    # query = "insert into students(s_id,s_name,s_age,s_year,s_branch) VALUES(%s,%s,%s,%s,%s)"
    # curObject.execute(query,(s_id,))

    
    op = int(input("Enter options Here :----"))
    if op == 1 :
        add_student()
