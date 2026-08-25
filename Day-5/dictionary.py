# -----------------------------------------
# Program: Dictionary
# -----------------------------------------

print("===== Dictionary =====")

student = {
    "Name": "Gayathri",
    "Age": 21,
    "Branch": "AIML",
    "CGPA": 9.2
}

print("Student Dictionary")

print(student)

print("\nName :", student["Name"])

print("CGPA :", student["CGPA"])

student["CGPA"] = 9.5

print("\nUpdated Dictionary")

print(student)

print("\nLoop through Dictionary")

for key, value in student.items():
    print(key, ":", value)