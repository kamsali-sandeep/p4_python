
def my_func(n):
    is_prime = True
    if number <=1:
        is_prime = False
        for i in range(2,number):
            if number % i == 0 :
                is_prime = False
    if is_prime:
        print("Prime")
    else:
        print("Not")

number = int(input())
my_func(number)