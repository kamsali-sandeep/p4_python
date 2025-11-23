# import random
# a=random.randint(0,1)
# if a == 0 :
#     print("heads")
# else:
#     print("tails")

# write a program which will select a random name a list
#names from a list of names of the person will have to pay for everybodys food bill
# import random 


# names = input("enter everybody names separted by commas:-")

# names_list = names.split(",")
# length = len(names_list)
# A = random.choice(names_list)
# print(f"{A} will pay the bill")


# project - 1 (conditional statements)
# import random
# rock = "🪨"
# paper = "📃"
# scissor ="✂️"
# game= [rock,paper,scissor]
# print(game)
# user_input=int(input("Enter you number(0-2):-"))
# if user_input >3 or user_input<0:
#     print("You entered invalid number - you lose !")
# else:
#     print("your_choice:")
#     print(game[user_input])
#     computer_choice =random.randint(0,2)
#     print("computer choice :")
#     print(game[computer_choice])
#     if computer_choice == user_input :
#         print("Its draw")
#     elif computer_choice ==0 and  user_input==2:
#         print("you Lose")
#     elif   user_input==0 and computer_choice ==2:
#         print("You win")
#     elif computer_choice > user_input :
#         print("you lose")
#     elif user_input > computer_choice:
#         print("You win")

# project - 2 (PASSWORD GENERATOR)
# print("==========Password generator===============")
# import random
# letters = ['a','b','c','d','e','f','g','h','i','j'
#            ,'k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
# numbers=[1,2,3,4,5,6,7,8,9,0]
# special_char=["!","@","#","$","%",'^',"*","&","(",")"]
# assume = int(input("how many letter do you want:-"))
# password = ""
# for i in range(1,assume):
#     char = random.choice(letters)
#     password+=char 
# A=(password)

# asuume_2 = int(input("How many numbers do you want:-"))
# for  j in range(1,asuume_2):
#     char1=random.choice(numbers)
#     password = password + str(char1)
# B = password

# assume_3 = int(input("How many symbols do yo want:-"))
# for k in range(1,assume_3):
#     char2 = random.choice(special_char)
#     password = password + str(char2)
# C = password 
# a=A,B,C
# random.shuffle(a)
# print(a)











