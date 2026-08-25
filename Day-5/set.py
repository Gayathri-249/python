# -----------------------------------------
# Program: Sets
# -----------------------------------------

print("===== Sets =====")

numbers = {10, 20, 30, 40, 20, 30}

print("Original Set :", numbers)

numbers.add(50)

print("\nAfter Add :", numbers)

numbers.update([60, 70])

print("After Update :", numbers)

numbers.remove(20)

print("After Remove :", numbers)

numbers.discard(100)

print("After Discard :", numbers)

set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("\nUnion :", set1.union(set2))

print("Intersection :", set1.intersection(set2))

print("Difference :", set1.difference(set2))

print("Symmetric Difference :", set1.symmetric_difference(set2))