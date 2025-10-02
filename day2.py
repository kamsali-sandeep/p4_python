#1.	Write a Python program to count how many times a character appears in a string.
#n="sandeep"
#char = "e" 
#count = 0 
#for i in n:
#    if i == char:
#        count+=1 
#print(count)
#         or 
#def my_func(string,char):
#    count = 0 
#    for i in string:
#        if i == char:
#            count+=1 
#    print(count)
#string = "sandeep"
#char="e"
#my_func(string,char)


#2.	Write a Python program to remove all spaces from a string
#string = "k a m s a l i S a n d e e p"
#spaces = " "
#for i in string:
#    if i!=spaces:
#        print(i,end="")

#def my_func(string,spaces):
#    for i in string:
#        if i !=spaces:
#            print(i,end="")
#string="KAMSALI SANDEEP ACHARYA"
#spaces = " "
#
#(my_func(string,spaces))
#3.	Write a Python program to find the longest word in a sentence.
#line = "i love my india"
#n = line.split()
#words=" "
#for i in n:
#    if len(i) > len(words):
#        words=i
#print(i)
#3.	Write a Python program to find the longest word in a sentence.
#list = [9,5,3,3,0,5,3,8,6,4]
#new =[]
#for i in list:
#    if i not in new:
#        new=new + [i] 
#print(new)

list=[9,5,3,3,0,5,3,8,6,4]
a={}
for i in list:
    if i in a:
        a[i]+=1 
    else:
        a[i]=1
print(a) 

