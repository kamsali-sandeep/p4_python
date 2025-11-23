# task doing *args and **kwargs
import math
def my_func(height,weight,cover):
    area = height * weight 
    no_of_cans = math.ceil(area / cover)
    print(f"you will need {no_of_cans} ")

h = int(input("Enter the height wall in meters :\n"))
w = int(input('Enter the weight wall in meters :\n'))
coverage = 7 
my_func(weight=w,height=h,cover=coverage)




# # multiply(2,3,-6,8)
# def my_func(*numbers):
#     multiply = 1 
#     for i in numbers:
#         multiply *= i 
#     print(multiply)
# my_func(2,3,-6,8)