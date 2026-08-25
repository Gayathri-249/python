# -----------------------------------------
# Program: Lambda Functions
# -----------------------------------------

print("===== Lambda Function =====")


square = lambda x: x * x

cube = lambda x: x ** 3

add = lambda a, b: a + b

print("Square of 5 =", square(5))

print("Cube of 4 =", cube(4))

print("Addition =", add(15, 20))


numbers = [12, 8, 25, 3, 40, 15]

print("\nOriginal List")

print(numbers)

numbers.sort(key=lambda x: x)

print("\nSorted List")

print(numbers)
