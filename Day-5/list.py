# -----------------------------------------
# Program: Lists
# -----------------------------------------

print("===== Lists =====")

fruits = ["Apple", "Banana", "Mango", "Orange"]

print("Original List :", fruits)

# Indexing
print("\nFirst Fruit :", fruits[0])
print("Last Fruit :", fruits[-1])

# Slicing
print("\nFirst Two Fruits :", fruits[:2])

# Update
fruits[1] = "Grapes"

print("\nAfter Update :", fruits)

# Loop
print("\nLooping through List")

for fruit in fruits:
    print(fruit)

print("\nLength :", len(fruits))