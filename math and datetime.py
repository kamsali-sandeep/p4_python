# import math 
# height = 5.6 
# res = math.floor(height)
# print(res,"res")
# 
# res2 = math.ceil(height)
# print(res2,"res2")
# 
# num= 3 
# res3 = math.sqrt(num)
# print(math.floor(res3),"res3")
# 
# num = 4
# print(int(math.sqrt(num))) 
# 
# 
# #       print(math)
# a = -400 
# print(int(math.fabs(a)))
## CURRENT DATE 
from datetime import date 
Cd= date .today()
print(Cd,"current date")
print(Cd.year,"YEAR")
print(Cd.month,"MONTH")
print(Cd.day,"DAY") # note : we use day
 


DOB = date(2003,9,12)
# print(DOB)
# print(DOB.year)
# print(DOB.month)
# print(DOB.day)
# print(DOB.isoweekday(),"WEAKDAY")
print(DOB.ctime())