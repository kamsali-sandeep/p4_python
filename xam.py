# 1. Python Program to check if a Number Is Positive Or Negative
num = 10 
if num > 0 :
    print("Positive integer")
elif num < 0 :
    print("Negative integer")
else:
    print("zero")

# 2. Python Program to Check Whether a Number is Even or Odd 
num = 3
if num % 2 == 0 :
    print ("Even Number")
elif num % 2==1 :
    print("Odd Number")
else:
    print("Enter a number some")

# 3. Python Program to Find the Sum of First N Natural Numbers
n = 8 
sum = 0 
for i in range(1,n+1):
    sum = sum + i 
print(sum)

# 4 . Python program to print sum of N natural numbers
num = 5 
sum_of_natural = 0 
for i in range(1,num + 1):
    sum_of_natural +=i 
print(sum_of_natural)

# 5. Find the Sum of Numbers in a given Range in Python
num = 5 
sum = 0 
for i in range(2,5+1):
    sum = sum  + i 
print(sum)

# 6. Find the Greatest of Two Numbers in Python
num1 = 20 
num2 = 40 
if num1 > num2 :
    print(num1)
else:
    print(num2)


# 7. Find the Greatest of the Three Numbers​ in Python
num1 = 20 
num2 = 30 
num3 = 10 
if num1 >=num2 and num1 >= num3 :
    print(num1)
elif num2 >= num1 and num2 >= num3 :
    print(num2)
else:
    print(num3)

#8. Leap Year Program in Python
year = 2020 
if year % 400 ==0  or (year % 4==0) and year % 100 !=0:
    print("Its a leap year")
else:
    print("its not a leap year")

#9. Prime Number Program in Python
n = 11
if n <= 1 :
    print('not a prime')
else:
    is_prime = True 
    for i in range(2,n):
        if n % i ==0 :
            is_prime = False 
            break 
    if is_prime:
        print(f"{n} is a prime number")
    else:
        print(f"{n} is a not prime number")


# 10 . Python Program to Print Prime Numbers In a Given Range

prime = []
for i in range(2,11):
    if i <=1:
        print("its not a prime number")
    else:
        is_prime = True 
        for j in range(2,i):
            if i%j==0:
                is_prime = False
                break 
        if is_prime:
            prime.append(i)
print("prime numbers between 2 and 10:",prime)

# 11. Sum of Digits of a Number in Python
number = 123 
num = str(number)
sum = 0
for i in num :
    sum = sum + int(i)
print(f"sum of digits is {sum}")

# 12. Armstrong Number in Python
number = 371 
num = str(number)
sum =0
length = len(num)
for i in num :
    sum = sum + (int(i) ** length)
# print(sum)
if sum == (number):
    print("its is a armstrong number")
else:
    print("its a not armstrong number")

# 13 .Reverse a Number in Python
num = 1234
reversed = ""
for i in str(num):
    reversed = (i) +reversed 
print(reversed)
# ================ or ============
num = 7386128511
temp = num 
rev = 0 
while num > 0 :
    remainder = num % 10 
    rev = (rev*10)+remainder
    num = num//10 
print(rev)
# =============== or ===============
num = 9533053864 
for i in str(num)[::-1]:
    print(i,end="")
print()


# 13 Palindrome Program in Python
num = 1221
rev = int(str(num)[::-1])
if rev == num :
    print("its a palindrome")
else:
    print("its a not palindrome")
 # ========================== or ==============
string = "madam"
rev = ""
for i in string:
    rev = i + rev
if rev == string :
    print("yes")
else:
    print("no")

# 14. Find the Armstrong Numbers between Two Intervals using Python

n1 = 150 
n2 = 160 
for i in range(n1,n2+1):
    num_str = str(i)
    # print(num_str) 
    sum = 0 
    length = len(num_str)
    for j in num_str:
        sum +=int(j) ** length 
    if sum == i :
        print(i)

# 15. Fibonacci Series in Python
number = 7
a,b = 0,1
for i in range(number):
    print(a,end=" ")
    a,b = b,a+b

# 16. Find the Nth Term of a Fibonacci Series in Python
n = 7
a = 0
b =1 
if n==1 :
    print(a)
elif n ==2 :
    print(b)
else:
    for i in range(3,n+1):
        c = a+b 
        a,b = b,c
print(b)
# 17 . Factorial of a Number in Python
n = 5 
fact = 1 
for i in range(1,5+1):
    fact= fact *i
print(fact)
#18. Python Program to find Power of a number
number = 2 
power = 3 
print(pow(number,power)) 
#===== or ====
n1 =2 
n2 =3 
for i in range(1,2+1):
    print(i ** n2)
    

#19. Python Program to Finding out the Prime Factors of a Number
num = 60 
n = num 
i =2 
while i<=n:
    if n % i ==0 :
        print(i,end=" ")
        n = n // i 
    else:
        i +=1 

print()
# 20 . Strong Number Program in Python 
num = 145
temp = num 
sum = 0 
while temp > 0:
    digit = temp% 10 
    fact =1 
    for i in range(1,digit+1):
        fact *=i 
    sum +=fact 
    temp //=10 
if sum == num :
    print("its a strong number")
else:
    print("its a not strong number")

# 21. Perfect Number in Python 
num = 28 
sum = 0
for i in range(1,num):
    if num % i == 0 :
        sum =sum + i
if (sum) == num :
    print("Perfect Number")
else:
    print("Not a Perfect Number")          
#  21. Automorphic number using Python 
num = 6
square = pow(num,2)
mod = pow(10,len(str(num)))
if square % mod==num :
    print("Its a Automorphic Number")
else:
    print("Its not an automorphic Number")

# ===== or ==== 
num = 5 
square = pow(num,2) # square = num ** 2 
if str(square).endswith(str(num)):
    print(num,"its a Automorphic Number")
else:
    print(num , "Its not a Automorphic Number")
# 22. Python Program to check Abundant Number
num = 12
sum = 1 
for i in range(2,num):
    if num%i ==0:
        sum =sum+i
if sum >num:
    print("its a Abundant number")
else:
    print("its not Abundant Number")

# 23. write a harshad number 
num = 18 
temp = num 
sum = 0 
while num > 0:
    digits = temp % 10
    sum = sum + digits 
    num //= 10 
if num % sum ==0:
    print(num,"its a harshad Number")
else:
    print(num,"it anot Harshad Number")
#24. friednly pair 
num1 = 6
num2 = 28 
def sum_of_divisiors(n):
    total = 0 
    for i in range(1,n+1):
        if n% i == 0 :
            total +=i 
    return total 
ratio1 = sum_of_divisiors(num1) / num1 
ratio2 =sum_of_divisiors(num2)/num2 
if ratio1 == ratio2 :
    print(num1 ,num2 ,"is a friendly pair")
else:
    print(num1,num2 ,"is not riendly pair")

