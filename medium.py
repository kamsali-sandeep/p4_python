# Write a program that takes a string, string should be of even length. Divide the string into two equals parts, check the number of vowels in both the parts of the string. If both parts of string have same number of vowels then return true otherwise return false.

# Testcase1	:  rebels
# Output     	:  true
# Explanation 	:  Given sring rebels divided into two parts, reb and els. In both parts vowels count is same that is 1(e is presented in both the parts) so it returns true.

# Testcase2	:  apples
# Output     	:  true
# Testcase1	:  mars
# Output     	:  false
# s = (input("Enter a string:-"))
# length = len(s)
# if length % 2 ==0:
#     mid = length //2
#     A = s[:mid]
#     B = s[mid:]
#     vowels = "AEIOUaeiou"
#     c1 = 0 
#     c2 = 0 
#     for i in A:
#         if i in vowels:
#             c1 = c1 +1 
#     for j in B :
#         if j in vowels:
#             c2 = c2 + 1 
#     if c1 == c2 :
#         print(True)
#     else:
#         print(False)
# else:
#     print("=============")

# Write a program that takes array of numbers as input, among the numbers in array, check how many numbers starts with the same digit and ends with the same digits. Print the count of such kind of numbers in the given array.

# Testcase1	:  [ 34, 88, 423, 121, 2382, 10]
# Output     	:  3
# Explanation : In the given array of number [ 34, 88, 423, 121, 2382, 10], the numbers 88, 121 and 2382 started with same digit and ended with the same digit. The count is 3.
# my_list = [ 34, 88, 423, 121, 2382, 10]
# count = 0 
# for i in my_list:
#     num = str(i)
#     if num[0] == num[-1]:
#         count +=1 
# print(count)
    
# Write a program that takes array of numbers as input, among the numbers in array, print the numbers which forms a prime number by adding one to it. Print such numbers in the given array separated b spaces.

# Testcase1	:  [ 7, 4, 7, 23, 10 ]
# Output     	:  4 10
# Explanation : In the given array of number [ 7, 4, 7, 23, 10 ] the numbers 4 and 10 by adding one to these numbers, they formed prime number 5 and 11. So the output is 4 10.
# arr = [ 7, 4, 7, 23, 10 ]
# for i in arr:
#     num = i + 1 
#     if num > 1 :
#         for j in range(2,num):
#             if num % j == 0 :
#                 break
#         else:
#                 print(num,end= "")



