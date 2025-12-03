# name = input("Enter your name: ")
# height = float(input("Enter your height: "))

# #Input Validation
# while True:
#     try:
#         age = int(input("Enter your age: "))
#         if age > 0:
#             break
#         else:
#             print("Age must be positive")
#     except ValueError:
#         print("Please enter a valid number!")

# #output Validation
# print(f"Hello, {name}!")
# print(f"You are {age} years old and {height} feet tall.")

# Exercises:
# 1. Create a simple calculator that takes two number and an operation from
# user.

# operation = input("Enter operation (+, -): ")

# num1 = float(input("Please enter first number: "))
# num2 = float (input("Please enter second number: "))

# if operation == '+':
#     result = num1 + num2
#     print("Result: ", result)
# elif operation == '-':
#     result = num1 - num2
#     print("Result: ", result)

# 2. Create a simple quiz program with 3 questions. At the end of the quiz,
# display score.

# score = 0
# answer1 = input("What is the capital of France? ")
# if answer1.lower() == "paris":
#     score += 1
#     answer2 = input("What is 2 + 2? ")
#     if answer2 == "4":
#         score += 1
#         answer3 = input("What is the largest planet in our solar system? ")
#         if answer3.lower() == "jupiter":
#             score += 1
#             print("Your score is: ", score, "/3")
#         else:
#             print("Your score is: ", score, "/3")
#     else:
#         answer3 = input("What is the largest planet in our solar system? ")
#         if answer3.lower() == "jupiter":
#             score += 1
#             print("Your score is: ", score, "/3")
#         else:
#             print("Your score is: ", score, "/3")
# else:
#     answer2 = input("What is 2 + 2? ")
#     if answer2 == "4":
#         score += 1
#         answer3 = input("What is the largest planet in our solar system? ")
#         if answer3.lower() == "jupiter":
#             score += 1
#             print("Your score is: ", score, "/3")
#         else:
#             print("Your score is: ", score, "/3")
#     else:
#         answer3 = input("What is the largest planet in our solar system? ")
#         if answer3.lower() == "jupiter":
#             score += 1
#             print("Your score is: ", score, "/3")
#         else:
#             print("Your score is: ", score, "/3")


## Conditional Statements:
# if-else: 2 conditions
# if-elif-else: multiple conditions

# age = 18

# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are a minor.")

# score = 85
# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# elif score >= 70:
#     grade = "C"
# elif score >= 60:
#     grade = "D"
# else:
#     grade = "F"

# print(f"Your grade is: {grade}")

# and: both conditions must be True
# or: at least one condition must be True

# user_age = 25
# has_license = True
# if user_age >= 18 and has_license:
#     print("You can drive.")
# else:
#     print("You cannot drive.")

# day = "Saturday"
# if day == "Saturday" or day == "Sunday":
#     print("It's the weekend!")
# else:
#     print("It's a weekday.")

# Nested conditions: Condition within condition

# weather = "Sunny"
# temperatture = 75
# if weather == "Sunny":
#     if temperatture > 70:
#         print("It's sunny and warm.")
#     else:
#         print("It's sunny but cool.")

#Exercise:
# 1. Write a program that categorizes BMI (Body Mass Index) into
# underweight(<18.5), normal weight(<24.9), overweight(<29.9), and
# obesity(<30.0). (formula = kg/m^2)

weight_kg = float(input("Enter your weight in kg: "))
height_m = float(input("Enter your height in meters: "))
bmi = weight_kg / (height_m ** 2)
print("Your BMI is: ", round(bmi,2))
if bmi < 18.5:
    print("You are underweight.")
elif bmi < 24.9:
    print("You have normal weight.")
elif bmi < 29.9:
    print("You are overweight.")
else:
    print("You have obesity.")



#LOOP:

# for loop

for i in range(5): 