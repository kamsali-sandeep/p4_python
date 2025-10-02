#EASY LEVEL QUESTION IN PYTHON
# 
#  1. Write a program to print the sum of the digits in the number
#number = int(input("enter a number:-"))
#sum = 0 
#for i in str(number):
#    sum +=int(i)
#print(sum)

#-----------------------------------------------------------------------

#2.Write a program to print reverse of the given number.  
#number = (input())
#reversed=""
#for i in number:
#    reversed=reversed + i 
#print(reversed[::-1])
#         (or)
#number = input("enter a number:--")
#length = len(number)
#n = length - 1 
#reversed = " "
#for i in range(n,-1,-1):
#    reversed+=number[i]
#print(reversed)
#      
#----------------------------------------------------------------------
# 3. Write a program to print factorial of the number.  
#number = int(input("enter a number:--"))
#factorial = 1 
#for i in range(1,number+1):
#    factorial =factorial*i
#print(factorial)
# -----------------------------------------------------------------------
# 4.Write a program to print middle character(s) in the given string or 
#string = input("eneter a string:--")
#length = len(string)
#if length % 2==0:
#    A = length//2-1 
#    B = length // 2
#    print(string[A],string[B])
#
#else:
#    c = length//2 
#    print(string[c])
#----------------------------------------------

# 5.Write a program to check whether the sum of digits in the number except  
#first digit and digit is equal to the sum of first digit and last digit of that  number. If both the sums are equal then print equal otherwise print not  equal  
#Testca

#number = input()
#first_digit = int(number[0])
#last_digit = int(number[-1])
#middle_digit = number[1:-1]
#middle_sum = 0 
#for i in middle_digit:
#    middle_sum=middle_sum+int(i)
#result=first_digit+last_digit
#if middle_sum==result:
#    print("Equal")
#else:
#    print("Not Equal")
#    
#-----------------------------------------------------------------------
#Write a program to check whether the digits in-between the first and last  
##digit are less than first and last digit, if yes then print true, otherwise print  false. 
#
n = int(input("enter a number:--"))
string = str(n)
first = int(string[0])
last = int(string[-1])
middle = string[1:-1]
flag = True 
for i in middle:
    if not int(i)< first and int(i)<last:
        flag = False 
        break 
print(flag)






# 6.Write a program to print the string after removing the duplicate characters  in the string. 

#number = input("enter in a string")
#new = ""
#for i in number:
#    if i not in new :
#        new +=i 
#print(new)
#

# 7. Write a program to convert all the upper case letters in the given string to  lower case letter and vice versa
#string = "Sandeep"
#n = ""
#for i in string:
#    if  i.isupper():
#        n +=i.lower()
#    elif i.islower():
#        n+=i.upper()
#    else:
#        n+=i
#print(n)
#
#list=[3,1,4,1,5,9]
#list.sort()
#print(list[-1])
#
# list = [3,1,4,1,5,9]
# num = list[0]
# for i in list:
#     if i > num:
#         num = i 
# print(num)
#
#list = [3,1,4,1,5,9]
#list.sort()
#print(list[-2])
#
# fibonacci series 
# Fibonacci Series using for loop

#n = int(input("Enter how many terms you want: "))
#a, b = 0, 1
#print("Fibonacci series:")
#
#for i in range(n):
#    print(a, end=" ")
#    a, b = b, a + b

#def my_func():
#    print("nenu eppude start chesanu")
#print("nen eppudoo start chesanu")
#my_func()
#print("nen enkka start cheyyaledhu ")



