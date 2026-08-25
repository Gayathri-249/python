print("===== Nested If =====")

age = int(input("Enter your age: "))
citizen = input("Are you an Indian Citizen (yes/no): ")

if age >= 18:
    if citizen == "yes":
        print("Eligible to Vote")
    else:
        print("Citizenship Required")
else:
    print("Not Eligible")