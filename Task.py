#Even or Odd Checker


# number = int(input("Enter a number: "))
# if number % 2 == 0: 
#     print(" even number")
# else:
#     print(" odd number")
    
    

# Ticket Price Calculator


# age = int(input("Enter your age: "))
# if age < 13:
#     print("Child")
# elif age <= 19:
#     print("Teenag")
# elif age <= 59:
#     print("Adult")
# else:
#     print("Senior")
    
    

#match-case

from unittest import case



a = int(input("Enter a value: "))
b = int(input("Enter b value: "))

operator = input("Enter operator (+, -, *, /): ")

match operator:

    case "+":
        print(a + b)

    case "-":
        print(a - b)

    case "*":
        print(a * b)

    case "/":
        print(a / b)

    case _:
        print("Invalid operator")







#Login Access Checker

# username = input("Enter your username: ")
# password = input("Enter your password: ")
# active=input("Is your account active? (yes/no): ")

# if username == "admin" and password == "Admin@123":
#     print("Access Sucessfull")
# else:
#     print("Access denied")



