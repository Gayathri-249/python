print("===== Nested Loops =====")

print("\nSquare Pattern")

for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()

print("\nNumber Pattern")

for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print("\nMultiplication Table of 5")

for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")