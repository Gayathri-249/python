# -----------------------------------------
# Program: Dictionary Methods
# -----------------------------------------

print("===== Dictionary Methods =====")

employee = {
    "Name": "Rahul",
    "Department": "AI",
    "Experience": 3
}

print("Original Dictionary")

print(employee)

print("\nKeys :", employee.keys())

print("Values :", employee.values())

print("Items :", employee.items())

print("\nGet Name :", employee.get("Name"))

employee.update({"Experience": 4})

print("\nAfter Update")

print(employee)

employee.pop("Department")

print("\nAfter Pop")

print(employee)

last_item = employee.popitem()

print("\nPopitem :", last_item)

print("\nDictionary After Popitem")

print(employee)

employee.clear()

print("\nAfter Clear")

print(employee)