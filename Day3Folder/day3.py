# # # # # # Write all your codes for Day 3 here.
# # # # # # COMMENT out the previous task before going on to the next task
# # # # # # print("hello from day3")

# # # # # ########################################################################
# # # # # # Task 1:
# # # # # myName = input("what is your name? ")
# # # # # myTitle = input("what is your title? ")
# # # # # myCommand = input("what is your command? ")
# # # # # print(myTitle ,myName, myCommand, "!")
# # # # # ########################################################################
# # # # # # Task 2: 
# # # # # M = "pneumoultramicroscopicsilosisvolcanolisis"
# # # # # for i in M:
# # # # #     print(i)
# # # # # print(f'{'"i"'}')
# # # # # var1 = 50
# # # # # var2 = 20
# # # # # print(var1 + var2)

# # # # name = str(input("what is your name?"))
# # # # num_pens = str(input("how many pens?"))
# # # # print(name + " bought "+ num_pens + " pens ")

# # # # # ########################################################################
# # # # # # Task 3:
# # # # num1 = int(input("what is your first number? "))
# # # # num2 = int(input("what is you second number? "))
# # # # sign1 = str(input("choose one (+ , - , / , *) from the brackets "))
# # # # if sign1 == "+" :
# # # #     print(str(num1) + " + " + str(num2) + " = " + str(num1 + num2))
# # # # elif sign1 == "/":
# # # #     print (str(num1) + " / " + str(num2) + " = " + str(num1 // num2))
# # # # elif sign1 == "*":
# # # #     print(str(num1) + " * " + str(num2) + " = " + str(num1 * num2))
# # # # elif sign1 == "-":
# # # #     print(str(num1) + " - " + str(num2) + " = " + str(num1 - num2))
# # # # else:
# # # #     print("ERROR, PLEASE TRY AGAIN")
    

# # # # # ########################################################################
# # # # # # Task 4:
# # # num_items = int(input("how many items are you buying?"))
# # # item1 = input("what item are you buying?")
# # # if item1 == "apple":
# # #     print ( " the cost of " + str(num_items) + " " + item1 + " is equal to " +  " $ " + str(num_items * 1))
# # # elif item1 == "orange":
# # #     print ( " the cost of " + str(num_items) + " " + item1 + " is equal to " +  " $ " + str(num_items * 1.5))
# # # elif item1 == "grapes":
# # #     print ( " the cost of " + str(num_items) + " " + item1 + " is equal to " +  " $ " + str(num_items * 2))
# # # else:
# # #     print("ERROR, PLEASE TRY")
# # # # # ########################################################################
# # # # # # Task 5:

# # age1 = int(input("1st age: "))
# # age2 = int(input("2nd age: "))
# # if age2 < age1:
# #     print("the first person is older than the second person")
# # elif age2 > age1:
# #     print("the second person is older than the first person")
# # else:
# #     print ("the second person is the same age as the first person")

# # # # # ########################################################################
# # # # # # Task 6:

# password = "passme"
# attempts = 0

# while attempts < 3:
#     guess = input("What is the password? ")

#     if guess == password:
#         print("Access granted")
#         break
#     else:
#         attempts += 1
#         print("Access denied .. please try again")

# if attempts == 3:
#     print("Too many attempts. You are locked out.")

# # # # # ########################################################################
# # # # # # Task 7:

# import random
# for i in range(10):
#     i = random.randint(1,100)
#     print(i)

# # # # # ########################################################################
# # # # # # Task 8

import random
num1 = random.randint(1,10)
num2 = random.randint(1,10)
ans1 = input("what is the sum of " +  str(num1)  + " + " + str(num2) + " ? ")
import random
num3 = random.randint(1,10)
num4 = random.randint(1,10)
import random
num5 = random.randint(1,10)
num6 = random.randint(1,10)
import random
num7 = random.randint(1,10)
num8 = random.randint(1,10)
if ans1 == str(num1 + num2):
    print("you are smart")
    ans2 = input(" what is " + str(num3) + " - " + str(num4) +" ? " )
    if ans2 == str(num3 - num4):
        print("you are smart")
        ans3 = input(" what is " + str(num5) + " * " + str(num6) + " ? ")
        if ans3 == str(num5 * num6):
            print("you are smart")
            ans4 == input(" what is " + str(num7) + " / " + str(num8) + " ? ")
            if ans4 == str(num7 / num8):
                print("you are smart")
            else: print("Go and see the principal")
        else: 
            print("Go and see the principal")
    else:
        print("Go and see the principal")
else:
    print("Go and see the principal.")


# # # # # ########################################################################
# # # # # # Additional exercises: