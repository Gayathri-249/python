# -----------------------------------------
# Program: List Methods
# -----------------------------------------

print("===== List Methods =====")

numbers = [10, 20, 30]

print("Original :", numbers)

numbers.append(40)
print("\nAppend :", numbers)

numbers.extend([50, 60])
print("Extend :", numbers)

numbers.insert(1, 15)
print("Insert :", numbers)

numbers.remove(30)
print("Remove :", numbers)

numbers.pop()
print("Pop :", numbers)

numbers.sort()
print("Sort :", numbers)

numbers.reverse()
print("Reverse :", numbers)

copy_list = numbers.copy()

print("Copy :", copy_list)

print("Count of 20 :", numbers.count(20))

print("Index of 20 :", numbers.index(20))

numbers.clear()

print("After Clear :", numbers)