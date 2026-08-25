# -----------------------------------------
# Program: Recursion
# -----------------------------------------

print("===== Recursion =====")


# Factorial using Recursion
def factorial(number):

    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)


num = int(input("Enter Number: "))

print("Factorial =", factorial(num))


# Countdown using Recursion
def countdown(n):

    if n == 0:
        print("Done!")
        return

    print(n)

    countdown(n - 1)


print("\nCountdown")

countdown(5)