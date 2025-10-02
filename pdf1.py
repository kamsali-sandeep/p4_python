# 1. Area of Square
# square = 5 
# area_of_square = square * square
# print(f"area of square is {area_of_square}")

# 2. Area of Rectangle
# lengths = int(input())
# breadth = int(input())
# area = lengths * breadth
# print(f"Area of rectangle {area}")

# 3. Area of Triangle
# base = 8 
# height = 5 
# area_of_triangle = ((1/2) * base * height)
# print(f"Area of triangle is { area_of_triangle}")

# 4. Perimeter of Square
# side = 6 
# perimeter_of_square = 4 * side 
# print(f"perimeter of square {perimeter_of_square}")

# 5. Perimeter of Rectangle
# lengths = 5 
# breadth = 3 
# perimeter_of_rectangle = (2 *(lengths + breadth))
# print(f"perimeter of rectangle {perimeter_of_rectangle}")

# 5. Perimeter of Rectangle
# side1 = 5 
# side2 = 6 
# side3 = 7 
# perimetr_of_triangle = side1 + side2 + side3
# print(f"Perimeter of triangle : {perimetr_of_triangle}")

# 7. Break Amount into 1000s, 500s, and Remaining Change
# Amount = 3700 
# thousands=Amount//1000
# Amount= Amount - (thousands*1000)
# Hun=Amount//500
# Amount= Amount - (Hun*500)
# print(Amount)

# 8. Convert Seconds into Hours, Minutes, and Seconds
# Question: Convert total seconds into hours, minutes, and seconds. - Input: - Total seconds = 3672 - Output: - Hours: 1 - Minutes: 1 - Seconds: 12

# total_seconds = 3672 
# hours = total_seconds // 3600
# minutes = (total_seconds % 3600) // 60
# seconds = total_seconds % 60
# print(f"hour:{hours}- Minutes : {minutes} - seconds:{seconds}")



#9. Sum of Marks (Maths, Physics, Chemistry)
#Question: Calculate the sum of marks in 3 subjects. - Input: - Maths = 85 - Physics = 90 - Chemistry = 88 - Output: - Total marks: 263

# maths = 85 
# physics = 90 
# chemistry = 88 
# sum = 0 
# for i in [maths,physics,chemistry]:
#     sum +=i 
# print(f"Total marks :{sum}")


# 10. Average of Marks (Maths, Physics, Chemistry)
# Question: Calculate the average of marks in 3 subjects. - Input: - Maths = 85 - Physics = 90 - Chemistry = 88 - Output: - Average marks: 87.67


# Maths =22
# Physics = 21
# Chemistry = 33
# sum = 0 

# for i in [Maths,Physics,Chemistry]:
#     sum +=i 
# Average = sum / 3 
# print(round(Average,2))


# 1. Check Even or Odd
# Question: Determine whether a number is even or odd. Explanation: A number is even if it is 
# divisible by 2. Otherwise, it’s odd. - Input: Number = 6 - Output: Even number

# n= int(input())
# if n % 2 == 0 :
#     print(f"EVEN NUMBER IS {n}")
# else:
#     print(f"ODD NUMBER{n}")


# 2. Divisible by 5 but Not by 10
# Question: Check if a number is divisible by 5 but not by 10.
# Explanation: Use modulo (%) to check if the number % 5 == 0 and number % 10 != 0. - Input: Number = 25 
# - Output: Satisfy
# number = int(input())
# if number % 5 ==0 and number % 10 !=0:
#     print("SATIFY NUMBER ")
# else:
#     print("doesnt satisfy")

# 3. Biggest Among Two Numbers
# Question: Find the biggest number among two. 
# Explanation: Use comparison operators (>) to check which number is greater. 
# -Input: A = 4, B = 7 - 
# Output: Biggest is: 7
# A = int(input())
# B = int(input())
# if A > B :
#     print(A)
# else:
#     print(B)

# 5. Divisible by 2, 3, and 6
# Question: Check if a number is divisible by 2, 3, and 6. 
# Explanation: If a number is divisible by both 2 and 3, it is also divisible by 6. 
# - Input: Number = 18 - Output: Satisfy

# number = int(input())
# if number % 2 ==0 or number % 3 ==0 or number % 6 ==0 :
#     print (f"the number is divisible by 2,3,6 :{number}")
# else:
#     print(f"the number is didnt divisible by 2,3,6:{number}")

# 6. Voting Eligibility
# Question: Check if a person is eligible to vote (age >= 18). 
# Explanation: A person is eligible to vote if their age is 18 or above. 
# - Input: Age = 19 - Output: Eligible to vote

# age = int(input())
# if age >= 18 :
#     print(f"You are eligible to vote")
# else:
#     print("you are not eligible to vote")

# Student Pass/Fail Based on All Subjects >= 35
# Question: Check if a student passed all subjects (maths, physics, chemistry). 
# Explanation: Student passes only if marks in all subjects are 35 or more. 
# - Input: Maths = 40, Physics = 36, Chemistry = 30 - Output: Fail
# maths = int(input())
# physics = int(input())
# chemistry = int(input())
# if maths >= 35 and chemistry>=35 and physics>=35 :
#     print("PASS")
# else:
#     print('FAIL')

# 8. Student Pass if Passed Any One Subject (>= 35)
# Question: Check if the student passed at least one subject. 
# Explanation: Use logical OR to check if any one subject has marks >= 35. 
# - Input: Maths = 20, Physics = 38, Chemistry = 25 - Output: Pass

# maths = int(input())
# physics = int(input())
# chemistry = int(input())
# if maths >= 35 or physics>=35 or chemistry >=35:
#     print("PASS")
# else:
#     print("FAIL")

# Question: Check if the student passed any two out of three subjects. 
# Explanation: Use a counter or logical conditions to verify two subjects >= 35. 
# - Input: Maths = 40, Physics = 20, Chemistry = 36 - Output: Pass
# maths = int(input())
# physics = int(input())
# chemistry = int(input())
# if (maths >=35 and physics>=35) or (maths >=35 and chemistry >=35) or (physics >=35 and chemistry >=35):

#     print("PASS")
# else:
#     print("FAIL")

# 10. Biggest Among Three Numbers
# Question: Find the biggest number among three. 
# Explanation: Compare each pair of numbers using if-else conditions. 
# - Input: A = 7, B = 4, C = 9 - Output: Biggest is: 9
# A = 7 
# B = 4 
# c = 9 
# if A >=B and A>=c :
#     print(f"BIGGEST NUMBER IS {A}")
# elif B>=c and B>=A:
#     print(f"BIGGEST NUMBER IS {B}")
# else:
#     print(f"BIGGEST NUMBER IS {c}")

# 12. Perfect Square or Not
# Question: Check if a number is a perfect square. 
# Explanation: A number is a perfect square if the square of its square root equals the number. 
# - Input: Number = 49 - Output: Perfect square
# import math 
# num = 48
# root = math.sqrt(num)
# if root  ==int(root) :
#     print("PERFECT NUMBER")
# else:
#     print("NOT PERFECT NUMBER")

# Question: Calculate how many cars are needed for a given number of people.
#  Explanation: Divide total people by 5 and round up using ceiling logic. - 
# Input: Members = 17 - Output: Cars needed = 4
# people = 17 
# tota_people = 5 
# cars = people // tota_people 
# if people% 5!=0:
#     cars+=1 
#     print(f"cars needed is {cars}")

# 14. Second Biggest Among Three Numbers
# Question: Find the second largest number among three inputs. 
# Explanation: Use sorting or nested conditions to find the second largest value. 
# - Input: A = 10, B = 25, C = 18 - Output: Second biggest: 18
# a = 10 
# b = 25
# c = 18 
# if (a>=b and a<=c) or (a>=c and a<=b):
#     second = a 
# elif (b >=c and b <=a) or (b<=c and b>=a):
#     second = b 
# else:
#     second = c 
# print("second number biggest is:" ,second)

# 15. Leap Year or Not
# Question: Check if a given year is a leap year. 
# Explanation: A year is a leap year if it is divisible by 4, and (not divisible by 100 unless divisible by 400). 
# - Input: Year = 2024 - Output: Leap year

# year = int(input())
# if year % 4==0 and year %100!=0 or year %400==0:
#     print("LEAP YEAR")
# else:
#     print("NOT A LEAP YEAR")


# ----------------------------------------PDF-3--------------------------------------------------
# 1. Print Numbers from 1 to n
# Question: Write a program to print numbers from 1 to n. 
# Explanation: Use a loop starting from 1 to n and print each number. 
# - Input: n = 5 - Output: 1 2 3 4 5

# n = 5 
# for i in range(1,n+1):
#     print(i)

# 2. Print Numbers from m to n
# Question: Write a program to print numbers from m to n. Explanation: Loop from m to n and print values. - Input: m = 3, n = 7 - Output: 3 4 5 6 7

# m = 3
# n = 7 
# for i in range(m,n+1):
#     print(i)
# 3. Print Numbers from n to 1 in Reverse
# Question: Write a program to print numbers in reverse from n to 1. Explanation: Use a loop starting from n and decrement to 1. - Input: n = 5 - Output: 5 4 3 2 1

# n = 5 
# for i in range(n,0,-1):
#     print(i)
# 4. Print Numbers from n to m in Reverse
# Question: Write a program to print numbers from n to m in reverse. Explanation: Start from n and go down to m. - Input: n = 10, m = 6 - Output: 10 9 8 7 6

# n =10 
# m = 6 
# for i in range(n,m-1,-1):
#     print(i)

# 5. Sum of n Natural Numbers
# Question: Write a program to calculate the sum of first n natural numbers. Explanation: Use formula or loop to sum from 1 to n. - Input: n = 5 - Output: 15
# n = 5 
# sum =  0
# for i in range(1,n+1):
#     sum = sum +i 
# print(sum)
# 6. Factorial of a Number
# Question: Write a program to find the factorial of a number. Explanation: Multiply all numbers from 1 to n. - Input: n = 5 - Output: 120

# n = 5 
# fact = 1 
# for i in range(1,n+1):
#     fact *=i 
# print(fact)

# 7. Sum of m to n Numbers
# Question: Write a program to find the sum of all numbers from m to n. Explanation: Loop from m to n and add values. - Input: m = 3, n = 6 - Output: 18

# m = 3
# n = 6 
# sum =0
# for i in range(m,n+1):
#     sum = sum + i 
# print(sum)

# 8. Product of m to n Numbers
# Question: Write a program to find the product of numbers from m to n. Explanation: Loop from m to n and multiply values. - Input: m = 2, n = 4 - Output: 24
# m = 2 
# n = 4 
# product =1
# for i in range(m,n+1):
#     product *=i 
# print(product)
# 9. Print Factors of a Number
# Question: Write a program to print all factors of a given number. Explanation: Check divisibility of number from 1 to n. - Input: n = 6 - Output: 1 2 3 6

# n = 6 

# for i in range(1,n+1):
#     if n % i ==0:
#         print(i)
        
# 10. Count of Factors
# Question: Write a program to count how many factors a number has. Explanation: Increment count when divisible. - Input: n = 6 - Output: 4

# n = 6 
# count = 0 
# for i in range(1,n+1):
#     if n % i ==0 :
#         count +=1
# print(count)

# 11. Prime Number Check
# Question: Check if a number is prime. Explanation: A number is prime if it has exactly 2 factors. - Input: n = 7 - Output: Prime
# n = 7 
# if n <=1:
#     is_prime = False 
# else:
#     is_prime=True
#     for i in range(2,n):
#         if n % i ==0 :
#             is_prime = False
#             break
#     if is_prime:
#         print("prime number")
#     else:
#         print("not a prime number")

# 12. Even Numbers from m to n
# Question: Print all even numbers between m and n. Explanation: Use loop and check if divisible by 2. - Input: m = 3, n = 10 - Output: 4 6 8 10

# m = 3 
# n = 10 
# for i in range(m,n+1):
#     if i % 2 ==0 :
#         print(i)

# # 13. Odd Numbers from m to n
# # Question: Print all odd numbers between m and n. Explanation: Check if number % 2 != 0. - Input: m = 3, n = 10 - Output: 3 5 7 9
# m , n = 3,10 
# for i in range(m,n+1):
#     if i % 2 !=0:
#         print(i)

# 14. Count of Even and Odd Numbers
# Question: Count how many even and odd numbers are in the range m to n. Explanation: Use counters for even and odd. - Input: m = 3, n = 7 - Output: Even = 2, Odd = 3
# m,n = 3,7
# even_count = 0 
# odd_count = 0 
# for i in range(m,n+1):
#     if i % 2 ==0 :
#         even_count+=1 
#     else:
#         odd_count +=1 
# print(f"even number is {even_count}")
# print(f"odd numbers is {odd_count}")
# 15. Reverse a String
# Question: Reverse a given string. Explanation: Use slicing or loop. - Input: “hello” - Output: “olleh”

# string = "hello"
# print(string[::-1])


# 16. Check for Palindrome String
# Question: Check if a string is a palindrome. Explanation: Compare string with its reverse. - Input: “madam” - Output: Palindrome
# string = "MADAM"
# reversed = ""
# for i in string :
#    reversed = i + reversed 
# if reversed == string:
#    print("palindrome")
# else:
#    print("not a palindrome")
# 17. Sum of Digits
# Question: Calculate the sum of digits of a number. 
# Explanation: Use loop and % 10 to extract digits. 
# - Input: 123 - Output: 6
# n = "123"
# sum = 0 
# for i in n :
#     sum +=int(i)
# print(sum).  or using loop %10 
n = 6 
# sum = 0 
# while n > 0 :
#     digits = n % 10 
#     sum +=digits 
#     n = n//10 
# print(sum)

# 18. Product of Digits
# Question: Calculate the product of digits. 
# Explanation: Multiply digits extracted from number. 
# - Input: 123 - Output: 6
# n = 123 
# product =1
# for i in str(n):
#     product *=int(i)
# print(product)

# Question: Check if a number is an Armstrong number. 
# Explanation: Sum of cube of digits equals the number. - 
# Input: 153 - Output: Armstrong number
# n = 153 
# string = str(n)
# length = len(string)
# # print(length)
# first = int(string[0] )
# second = int(string[1])
# third = int(string[2])
# cube1 = pow(first,length)
# cube2 = pow(second,length)
# cube3 = pow(third,length)
# sum=cube1+cube2+cube3 
# if(sum == n):
#     print(f"{n} the given number is armstrong")
# else:
#     print(f"{n} the given number is not a armstrong") 

   # or
n = 153 
length = len(str(n))
# print(length)
# sum = 0 
# for i in str(n):

#     sum += int(i) **length 
# if n == sum :
#     print("ARMSTRONG")
# else:
#     print("NOT A ARMSTRONG")

# 20. Reverse a Number
# Question: Reverse the digits of a number. 
# Explanation: Use loop with % and // to reverse. 
# - Input: 123 - Output: 321

# n = 123 
# reversed = 0
# while n > 0 :
#     digit = n % 10 
#     reversed = reversed*10 + digit
#     n = int(n) //  10
# print(reversed)
# 21. Palindrome Number Check
# Question: Check if a number is a palindrome. Explanation: Compare number with its reverse. - Input: 121 - Output: Palindrome

# n = 121
# reversed = ""
# for i in str(n):
#     reversed = i + reversed 
# if reversed == str(n) :
#     print("is_palindrome")
# else:
#     print("not a palindrome")

# 22. Count Vowels in String
# Question: Count number of vowels in a string. Explanation: Loop and check for a, e, i, o, u. - Input: “apple” - Output: 2

# string = "apple"
# count = 0 
# for i in string:
#     if i in "AEIOUaeiou":
#         count+=1 
# print(count)

# 23. Count Consonants in String
# Question: Count consonants in a string. Explanation: Check for alphabetic characters not vowels. - Input: “apple” - Output: 3
# string = "apple"
# count = 0 
# for i in string:
#     if i not in "AEIOUaeiou":
#         count+=1 
# print(count)

# 24. Count Vowels and Consonants
# Question: Count vowels and consonants in input string. Explanation: Maintain two counters. - Input: “apple” - Output: Vowels = 2, Consonants = 3

# string ="apple"
# vowels = 0 
# consonant = 0 
# for i in string:
#     if i in "aeiouAEIOU":
#         vowels +=1 
#     else:
#         consonant +=1 
# print(f"count of vowels is : {vowels}")
# print(f"count of consonant is : {consonant}")


# 25. Perfect Number Check
# Question: Check if a number is perfect. Explanation: Sum of proper divisors equals the number. - Input: 28 - Output: Perfect number
# n = 28
# sum = 0 
# for i in range(1,n):
#     if n % i ==0 :
#         sum +=i 
# if sum == n :
#     print("Perfect Number")
# else:
#     print("not a perfect number")

# 26. Neon Number Check
# Question: Check if a number is a neon number. 
# Explanation: Square the number, sum digits, match original. 
# - Input: 9 - Output: Neon number
# n = 9
# sum = 0 
# square_number = n **2 
# for i in str(square_number):
#     sum +=int(i) 
# if sum == n :
#     print(f"{n} is a neon number")
# else:
#     print(f"{n} is a not a neon number")
    
# 27. Strong Number Check
# Question: Check if a number is a strong number. 
# Explanation: Sum of factorial of digits equals the number. - Input: 145 - Output: Strong number
# def factorial (num):
#     fact = 1 
#     for i in range(1,num+1):
#         fact *=i
#     return fact 
# n = 145 
# sum = 0 
# for j in str(n):
#     sum +=factorial(int(j)) 
# if sum == int(n) :
#     print("Strong number")
# else:
#     print("Not a strong number")

# 28. Harshad Number Check
# Question: Check if a number is divisible by the sum of its digits. Explanation: Calculate digit sum and check divisibility. - Input: 18 - Output: Harshad number
# n = 18 
# sum = 0 
# for i in str(n):
#     sum +=int(i)
# if n % sum ==0 :
#     print("its a harshad number")
# else:
#     print("not a harshad number")

# 29. Fibonacci Series
# Question: Print the Fibonacci series up to n terms. Explanation: Start with 0, 1 and continue with sum of last two. - Input: n = 5 - Output: 0 1 1 2 3
# n = 5 
# a,b = 1,0
# for i in range(n):
#     a,b=b,a+b 
#     print(a,end=" ")

#---------------------------------pdf-4----------------------------------------------
# 🔷 Square, Rectangle, and Triangle Patterns (1–15)
# 1.	Solid Square Pattern
# Problem: Print a solid square of stars of size n.
# Input: n = 4
# Output:

# n = 4 
# for i in range(1,n+1):
#     print("* "*n)
# 2.	Solid Rectangle Pattern
# Problem: Print a solid rectangle of m rows and n columns.
# Input: m = 3, n = 5
# Output:
# m = 3 
# n = 5 
# for i in range(m,n+1):
#    print("* "*n)
# 3.	Right-Angled Triangle (Left-Aligned)
# Problem: Print a left-aligned right-angled triangle.
# Input: n = 5
# Output:
# n = 5 
# for i in range(1,n+1):
#     print("* "*i)
# 4.	Right-Angled Triangle (Right-Aligned)
# Input: n = 5
# Output:
# rows = 5
# for i in range(rows):
#    for j in range(i,rows):
#       print(' ',end=" ")
#    for j in range(i+1):
#       print("*",end=" ")
#    print( )
# 5.	Inverted Triangle (Left-Aligned)
# Input: n = 5
# Output:
# rows = 5 
# for i in range(rows):
#    for j in range(rows-i):
#       print("*",end=" ")   
#    print()

# 6.	Inverted Triangle (Right-Aligned)
# Input: n = 5
# Output:
# rows = 5 
# for i in range(rows):
#    for j in range(1,i+1):
#       print(" ",end=" ")
#    for j in range(rows-i):
#       print("*",end=" ")
#    print()
# 7.	Centered Pyramid Pattern
# Input: n = 4
# Output:
# n= 4 
# for i in range(n):
#    for j in range(n-i):
#       print(" ",end=" ")
#    for j in range(i+1):
#       print("*",end=" ")
#    for j in range (i):
#       print("*",end=" ")
#    print()
# 8.	Diamond Pattern
# Input: n = 3
# Output:
# rows = 3
# for i in range(rows):
#    for j in range(rows-i):
#       print(" ",end=" ")
#    for j in range(i+1):
#       print("*",end=" ")
#    for j in range(i):
#       print("*",end=" ")
#    print()
# for i in range(rows-2,-1,-1):
#    for j in range(rows-i):
#       print(" ",end=" ")
#    for j in range(i+1):
#       print("*",end=" ")
#    for j in range(i):
#       print("*",end=" ")
#    print()
# 9.	Butterfly Pattern
# Input: n = 4
# Output:
rows = 4 




   
   
   



      


