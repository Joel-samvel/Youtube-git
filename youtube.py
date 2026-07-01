#                                        *  VARIBLS  *

# a = 10
# b = 10
# print(a+b)

# output = 20 

#         ----------------------------------------------------------------------------------------------------

#                                        *  TYPE CASTING  *

# a = int("10")
# b = int("20")
# c = a+b
# print(c)

# output = 30 becasue we have used the int. without int output is 1020

#         ----------------------------------------------------------------------------------------------------

#                                        *  USER INPUTS  *

# a =int(input())    ---->  15
# b =int(input())    ---->  15
# c = a+b            ---->  30

# print(c)

# output = 30 since we have add int before the input the value does not save as string like 1515

# name = input("Enter your name: ")
# print("Name: ",name)
# name = input("enter your name")
# print("name: ",name)

#  Output = Enter your name: Samvel

#         ----------------------------------------------------------------------------------------------------

#                                             Task 1  Enter user inputs

# name = input("Enter your name: ") 
# age = input("Enter your age: ")                 

# print("My name is:", name)
# print("My age is:", age)
# print("I like to play games")

# output = Enter your name: Vincenzo
#          Enter your age: 27
#          My name is: Vincenzo
#          My age is: 27
#          I like to play games

#         ----------------------------------------------------------------------------------------------------

#                                             Task 2 Enter user inputs

# name = input("Enter your name: ")                 
# age = int(input("Enter your age: "))
# address = input("Enter your address: ")

# print("My name is: ", name)
# print("My age is: ",age)
# print("My address is: ",address)

# output = Enter your name: Joel samvel
#          Enter your age: 25
#          Enter your address: kerala
#          My name is:  Joel samvel
#          My age is:  25
#          My address is:  kerala

#         ----------------------------------------------------------------------------------------------------

#                                             Task 3  Enter user inputs

# a = 2                                           
# b = 3
# c = 4

# print(a*b*c)
# print(a+b+c)
# print((a*b*c) / (a+b+c)) 

# output = 24
#          9
#          2.6

#         ----------------------------------------------------------------------------------------------------

#                                             Task 4  Enter user inputs

# name = input("Enter your name: ")
# score = int(input("Enter your score: "))
# department = input("Enter your department: ")

# print("My name is: ",name)
# print("My score is: ",score/10,("/10"))    
# print("My department is: ",department)

# output =  Enter your name: Joel
#           Enter your score: 78
#           Enter your department: B.com
#           My name is:  Joel
#           My score is:  7.8
#           My department is:  B.com

#          *for the output as 7.8/10  ---> print("my score is: ",score/10,"/10")

#         ----------------------------------------------------------------------------------------------------

#                                        *   IF ELSE  *

# if(True):
#     print("yes")
# else:
#     print("no") 

#     output =  yes

# rcb="win"
# if(rcb == "win"):
#     print("Ee sala cup namde")
# else:
#     print("better luck next time")

#     output =   Ee sala cup namde    --->  if(rcb == "win")
#     output =   better luck next time  --->  if(rcb == "lose")

#         ----------------------------------------------------------------------------------------------------

#                                             Task 1  IF ELSE STATEMENT

# meghna=input("meghna died or live? :")
# if(meghna=="died"):
#     print("suriya meets priya")
# else:
#     print("suriya weds meghna")

#      output =   if we enter input as died ---> suriya meets priya
#      output =   if we enter input as live ---> suriya weds meghna

#         ----------------------------------------------------------------------------------------------------

#                                             Task 2  IF ELSE STATEMENT

# mark = int(input("Enter your mark: "))

# if(mark>35):
#     print("your have passed")
# else:
#     print("you have failed")

#      output =   if we enter mark as 40  ---> your have passed 
#      output =   if we enter mark as 30  ---> you have failed 
#      since we have add int before the input the value does not save as string 

#         ----------------------------------------------------------------------------------------------------

#                                             Task 3  IF ELSE STATEMENT

# income = int(input("Enter your salary: "))

# if(income>7000):
#     print("Not eligible for scholarship")
# else:
#     print("Your are eligible for scholarship")

#      output =   if we enter salary as 7500  ---> Not eligible for scholarship 
#      output =   if we enter salary as 6500  ---> Your are eligible for scholarship 

#         ----------------------------------------------------------------------------------------------------

#                                             Task 4  IF ELSE STATEMENT WITH MODULO DIVISION

# number = int(input("Enter your value: "))

# if(number%3 == 0 and number%5 == 0):
#     print("Value is divisible by both 3 and 5")
# else:
#     print("Value is not divisible by both 3 and 5")

#     output =   if we enter value as 30 --->  Value is divisible by both 3 and 5
#     output =   if we enter value as 35 ---> Value is not divisible by both 3 and 5
#      since we have add if(number%3 == 0 and number%5 == 0)  the division must end as zero so it will print if statement 

#         ----------------------------------------------------------------------------------------------------

#                                             Task 5  IF ELSE STATEMENT WITH MODULO DIVISION

# number = int(input("Enter your value: "))

# if(number%2 == 0):
#     print("Enter value is even number")
# else:
#     print("Enter value is odd number")

#     output =   if we enter value as 10 --->  Value is even number
#     output =   if we enter value as 15 --->  Value is odd number

#             ----------------------------------------------------------------------------------------------------

#                                             Task 6  IF ELSE STATEMENT WITH GREATER OR LESS THAN

# mark = int(input("Enter your mark: "))

# if (mark < 35):
#     print("Poor student")
# elif (mark >=35 and mark <75):
#     print("Average student")
# elif(mark>=75 and mark <=100):
#     print("Good student")
# else:
#     print("Invalid mark")

#                 ----------------------------------------------------------------------------------------------------

#                                             Task 7  IF ELSE STATEMENT WITH ADD, SUB, MULTI, DIVI


# a = int(input("Enter your value for A: "))
# b = int(input("Enter your value for B: "))

# calculate = input("add/sub?multi/divi: ")

# if(calculate == "add"):
#     print(a+b)
# elif(calculate == "sub"):
#     print(a-b)
# elif(calculate =="multi"):
#     print(a*b)
# elif(calculate == "divi"):
#     print(a/b)
# else:
#     print("Invalid")

#         ----------------------------------------------------------------------------------------------------

#                                             Task 8 IF ELSE STATEMENT WITH MODULO DIVISION


# score = int(input("Enter your score percentage: "))

# if(score>=70):
#     input("Enter your name: ")
#     input("Enter your department: ")
#     input("Enter your location: ")
#     print("Your eligible")
# else:
#     print("I am sorry your not eligible")

#         ----------------------------------------------------------------------------------------------------

#                                             Task 9 IF ELSE STATEMENT WITH MODULO DIVISION


# salary = int(input("Enter your salary: "))
# age = int(input("Enter your age: "))

# if(salary>=20000 or age <= 25):
#     loan = int(input("Enter your loan amount: "))
#     if(loan >= 50000):
#         print("Maximum loan amout is 50000")
#     else:
#         print("Your are eligible for loan")
# else:
#     print("I am sorry your not eligible for loan")

#         ----------------------------------------------------------------------------------------------------

#                                             Task 10 IF ELSE STATEMENT WITH MODULO DIVISION


# Tamil = int(input("Enter your value Tamil: "))
# English = int(input("Enter your value English: "))
# Maths = int(input("Enter your value Maths: "))
# Science = int(input("Enter your value Science: "))
# Social = int(input("Enter your value Social: "))

# Total_marks = int(Tamil + English + Maths + Science + Social)
# print("Total marks: ",Total_marks)

# average = Total_marks/5
# print("Total average: ",average)

# if(average<35):
#     print("Additional class needed")
# else:
#     print("Your good to go")

# #         ----------------------------------------------------------------------------------------------------

#                                        *   FOR LOOP  *

# for i in "apple":
#     print(i)

# for samvel in "He is good stduent":     ---> samvel is varible
#     print(samvel)

# for i in range(11):    --->   range(11) start from 0 to 10 
#     print(i)

# for i in range(1,11):    
#     print(i)

#                          ---> range(1,11) starts from 1 to 10 cause we add the value as 1 for starting point 
#                          ---> if we enter value as 5 it will start from 5 to 10


# for i in range(1,11):
#     print(i, "x 5 =", i*5)   --->  create 5 table 

# for i in range(1,21):
#     print(i,"x 2 = ", i*2)    --->  create 2 table 

# for i in range(8+1,15):    --->  +1 add the value and start form that. ex --> 8+1 starts from 9,10,11,12,13 and 14.
#     print(i)

# a = int(input("Enter your value for a: "))
# b = int(input("Enter your value for b: "))

# for i in range(a+1,b):
#     print(i)

# count = 0
# for i in range(1,11):
#     if(i%2==0):
#         count = count+1
# print(count)

# for i in range(1,11):
#     if(i%2 != 0):
#         print(i)

# #         ----------------------------------------------------------------------------------------------------

#                                             Task 1 count total num of odd and even numbers from 1 to 10

# count_odd = 0
# count_even = 0

# for i in range(1,15):
#     if(i%2 == 0):
#         count_odd = count_odd+1
#     else:
#         count_even = count_even+1
# print("Total number of odd numbers: ",count_odd)
# print()
# print("Total number of even numbers: ",count_even)

#          ----------------------------------------------------------------------------------------------------

#                                             Task 2 count the num which are divisible by 3 and 5 from 1 to 100

# count = 0 

# for i in range(1,101):
#     if(i%3 ==0 and i%5 == 0):
#         count = count+1
# print(count)

#          ----------------------------------------------------------------------------------------------------

# a =[]

# for i in range(1,11):
#     num =int(input("Enter your value: "))
#     a.append(num)
# print(a)

# # a = [10,20,30]

# a.append([40,50,60,70,80,90,100])

# print(a)

#          ----------------------------------------------------------------------------------------------------


# a =[]

# for i in range(1,11):
#     num = int(input("Enter your value: "))
#     a.append(num)
# print(a)

# sum = 0

# for i in a:
#     sum =sum+i
# print("Total sum = ",sum)
# print("Total average = ",sum/10)

#          ----------------------------------------------------------------------------------------------------

# a =[]
# sum = 0

# for i in range(1,8):
#     num = int(input("Enter your value: "))
#     a.append(num)
# print(a)
# for i in a:
#     sum = sum+i
# print("Total sum = ",sum)

#          ----------------------------------------------------------------------------------------------------

#                                         Print the cubes of numbers from 1 to 5.

# for i in range(1,6):
#     print(i*i*i)

#           ----------------------------------------------------------------------------------------------------
#                                        *   NESTED FOR LOOP  *

# for i in range(1,6):
#     for j in range(1,11):
#         print(j,"Apple")

#           ----------------------------------------------------------------------------------------------------

# for i in range(1,3):
#     print("week :",i,)
#     for j in range(1,4):
#         print("day :",j)

#          ----------------------------------------------------------------------------------------------------

# for i in range(1,5):
#     print()
#     for j in range(1,i+1):
#         print(j,end="")

#          ----------------------------------------------------------------------------------------------------


# name = ["sam", "John", "Sahil", "vicky", "Vishal"]

# print("sorted: ", sorted(name, key=len))

#          ----------------------------------------------------------------------------------------------------
