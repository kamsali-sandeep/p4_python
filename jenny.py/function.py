# name = input("Enter your name:-")
def my_func(name):
    print(f"hi {name}")
    print("Are you comfortable rotational shifts!!!")
my_func("sandeep")


def add(a,b):
    c = a+b
    print(c)
add(1,2)




def my_func(*numbers,):
    sum = 0 
    for i in numbers:
        sum = sum + i 
    print(f"sum is {sum}")
my_func(1,2,3,4,56,8,)
my_func(1,2,3)
my_func(1,2)

def my_func(*numbers):
    mut =1 
    for i in numbers:
        mut *= i 
    print(mut)
my_func(2,3-6,8)



#  keywordarguments **kWargs
def my_func(*args,**kwargs):
    for i , j in kwargs.items():
        print(i,j)
    print(args)
my_func(1,2,3,name = "sandy",age = 30 , role = "Python")
my_func(1,2,3,4,5,name = "vishnu",age = 40, role = "SQL")