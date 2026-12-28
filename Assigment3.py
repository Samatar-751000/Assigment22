#1: Indentation is important in Python because it defines a block of code. It tells Python which statements belong together.

#2:- if: Used to check one condition.
# - if-else: Used to choose between two possibilities.
# - elif: Used to check multiple conditions.

# EVC-PLUS
print("Welcome to EVC Plus")

phone = input("Enter phone number: ")
amount = float(input("Enter amount: "))

pin = input("Enter your PIN: ")

if pin == "1234":
    print("Money sent successfully!")
    print("Receiver:", phone)
    print("Amount:", amount)
else:
    print("Incorrect PIN")

# voting
age = int(input("Enter your age: "))
nationality = input("Enter your nationality: ")

if age >= 18 and nationality.lower() == "somali":
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")

# pos+ , neg- , ze0
number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# even or odd
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")

