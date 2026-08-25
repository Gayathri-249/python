# -----------------------------------------
# Program: Return Statement
# -----------------------------------------

print("===== Return Statement =====")


def add(a, b):
    return a + b


def square(number):
    return number ** 2


num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

result = add(num1, num2)

print("Addition =", result)

number = int(input("Enter Number: "))

print("Square =", square(number))