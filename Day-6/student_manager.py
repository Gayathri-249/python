import os
# ==========================================================
# Project : Smart Student Record Manager
# Week 1 Mini Project - AI Engineering Roadmap
# Author : S. Gayathri
# ==========================================================

# List to store student records
students = []


# -----------------------------
# Display Project Title
# -----------------------------
def display_title():
    print("\n" + "=" * 55)
    print("         SMART STUDENT RECORD MANAGER")
    print("=" * 55)


# -----------------------------
# Display Main Menu
# -----------------------------
def display_menu():
    print("\nPlease Choose an Option:\n")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Student Statistics")
    print("7. Sort Students")
    print("8. Save Records")
    print("9. Load Records")
    print("10. Exit")


# ==========================================================
# Add Student
# ==========================================================
def add_student():

    print("\n========== Add Student ==========")

    roll_no = input("Enter Roll Number : ")

    # Check duplicate Roll Number
    for student in students:
        if student["Roll No"] == roll_no:
            print("\nStudent with this Roll Number already exists!")
            return

    name = input("Enter Name        : ")
    age = int(input("Enter Age         : "))
    branch = input("Enter Branch      : ")
    cgpa = float(input("Enter CGPA        : "))

    student = {
        "Roll No": roll_no,
        "Name": name,
        "Age": age,
        "Branch": branch,
        "CGPA": cgpa
    }

    students.append(student)

    print("\nStudent Added Successfully!")


# ==========================================================
# View Students
# ==========================================================
def view_students():

    print("\n========== Student Records ==========")

    if len(students) == 0:
        print("No student records available.")
        return

    for i, student in enumerate(students, start=1):

        print(f"\nStudent {i}")
        print("-" * 30)
        print("Roll No :", student["Roll No"])
        print("Name    :", student["Name"])
        print("Age     :", student["Age"])
        print("Branch  :", student["Branch"])
        print("CGPA    :", student["CGPA"])


# ==========================================================
# Search Student
# ==========================================================
def search_student():

    print("\n========== Search Student ==========")

    roll_no = input("Enter Roll Number to Search: ")

    for student in students:

        if student["Roll No"] == roll_no:

            print("\nStudent Found")
            print("-" * 30)
            print("Roll No :", student["Roll No"])
            print("Name    :", student["Name"])
            print("Age     :", student["Age"])
            print("Branch  :", student["Branch"])
            print("CGPA    :", student["CGPA"])
            return

    print("\nStudent Not Found!")

# ==========================================================
# Update Student
# ==========================================================
def update_student():

    print("\n========== Update Student ==========")

    roll_no = input("Enter Roll Number to Update: ")

    for student in students:

        if student["Roll No"] == roll_no:

            print("\nCurrent Details")
            print("-" * 30)
            print("Name   :", student["Name"])
            print("Age    :", student["Age"])
            print("Branch :", student["Branch"])
            print("CGPA   :", student["CGPA"])

            print("\nEnter New Details")

            student["Name"] = input("New Name   : ")
            student["Age"] = int(input("New Age    : "))
            student["Branch"] = input("New Branch : ")
            student["CGPA"] = float(input("New CGPA   : "))

            print("\nStudent Updated Successfully!")
            return

    print("\nStudent Not Found!")


# ==========================================================
# Delete Student
# ==========================================================
def delete_student():

    print("\n========== Delete Student ==========")

    roll_no = input("Enter Roll Number to Delete: ")

    for student in students:

        if student["Roll No"] == roll_no:

            students.remove(student)

            print("\nStudent Deleted Successfully!")
            return

    print("\nStudent Not Found!")


# ==========================================================
# Student Statistics
# ==========================================================
def student_statistics():

    print("\n========== Student Statistics ==========")

    if len(students) == 0:
        print("No student records available.")
        return

    # ------------------------------------
    # Total Students
    # ------------------------------------
    total_students = len(students)
    print(f"\nTotal Students : {total_students}")

    # ------------------------------------
    # Average CGPA
    # ------------------------------------
    total_cgpa = 0

    for student in students:
        total_cgpa += student["CGPA"]

    average = total_cgpa / total_students

    print(f"Average CGPA  : {average:.2f}")

    # ------------------------------------
    # Class Topper
    # ------------------------------------
    topper = students[0]

    for student in students:

        if student["CGPA"] > topper["CGPA"]:
            topper = student

    print("\nClass Topper")
    print("-" * 30)
    print("Roll No :", topper["Roll No"])
    print("Name    :", topper["Name"])
    print("Branch  :", topper["Branch"])
    print("CGPA    :", topper["CGPA"])

    # ------------------------------------
    # Lowest CGPA
    # ------------------------------------
    lowest = students[0]

    for student in students:

        if student["CGPA"] < lowest["CGPA"]:
            lowest = student

    print("\nLowest CGPA")
    print("-" * 30)
    print("Roll No :", lowest["Roll No"])
    print("Name    :", lowest["Name"])
    print("Branch  :", lowest["Branch"])
    print("CGPA    :", lowest["CGPA"])

    # ------------------------------------
    # Branch-wise Student Count
    # ------------------------------------
    print("\nBranch-wise Student Count")
    print("-" * 30)

    branch_count = {}

    for student in students:

        branch = student["Branch"]

        if branch in branch_count:
            branch_count[branch] += 1
        else:
            branch_count[branch] = 1

    for branch, count in branch_count.items():
        print(f"{branch} : {count}")

# ==========================================================
# Sort Students
# ==========================================================
def sort_students():

    if len(students) == 0:
        print("\nNo student records available.")
        return

    while True:

        print("\n========== Sort Students ==========")
        print("1. Sort by Roll Number")
        print("2. Sort by Name")
        print("3. Sort by CGPA (Highest to Lowest)")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        # -----------------------------
        # Sort by Roll Number
        # -----------------------------
        if choice == "1":

            sorted_students = sorted(students, key=lambda student: student["Roll No"])

            print("\nStudents Sorted by Roll Number")
            print("-" * 45)

            for student in sorted_students:

                print(f"Roll No : {student['Roll No']}")
                print(f"Name    : {student['Name']}")
                print(f"Age     : {student['Age']}")
                print(f"Branch  : {student['Branch']}")
                print(f"CGPA    : {student['CGPA']}")
                print("-" * 45)

        # -----------------------------
        # Sort by Name
        # -----------------------------
        elif choice == "2":

            sorted_students = sorted(students, key=lambda student: student["Name"].lower())

            print("\nStudents Sorted by Name")
            print("-" * 45)

            for student in sorted_students:

                print(f"Roll No : {student['Roll No']}")
                print(f"Name    : {student['Name']}")
                print(f"Age     : {student['Age']}")
                print(f"Branch  : {student['Branch']}")
                print(f"CGPA    : {student['CGPA']}")
                print("-" * 45)

        # -----------------------------
        # Sort by CGPA
        # -----------------------------
        elif choice == "3":

            sorted_students = sorted(
                students,
                key=lambda student: student["CGPA"],
                reverse=True
            )

            print("\nStudents Sorted by CGPA")
            print("-" * 45)

            for student in sorted_students:

                print(f"Roll No : {student['Roll No']}")
                print(f"Name    : {student['Name']}")
                print(f"Age     : {student['Age']}")
                print(f"Branch  : {student['Branch']}")
                print(f"CGPA    : {student['CGPA']}")
                print("-" * 45)

        # -----------------------------
        # Back
        # -----------------------------
        elif choice == "4":
            break

        else:
            print("\nInvalid Choice!")

        input("\nPress Enter to Continue...")


# ==========================================================
# Save Records
# ==========================================================
def save_records():

    if len(students) == 0:
        print("\nNo student records to save.")
        return

    with open("students.txt", "w") as file:

        for student in students:

            line = (
                student["Roll No"] + "," +
                student["Name"] + "," +
                str(student["Age"]) + "," +
                student["Branch"] + "," +
                str(student["CGPA"]) + "\n"
            )

            file.write(line)

    print("\nRecords Saved Successfully!")

# ==========================================================
# Load Records
# ==========================================================
def load_records():

    if not os.path.exists("students.txt"):
        print("\nNo saved file found.")
        return

    students.clear()

    with open("students.txt", "r") as file:

        for line in file:

            data = line.strip().split(",")

            student = {

                "Roll No": data[0],
                "Name": data[1],
                "Age": int(data[2]),
                "Branch": data[3],
                "CGPA": float(data[4])

            }

            students.append(student)

    print("\nRecords Loaded Successfully!")




# ==========================================================
# Main Program
# ==========================================================
while True:

    display_title()
    display_menu()

    choice = input("\nEnter your choice (1-10): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
         search_student()

    elif choice == "4":
         update_student()

    elif choice == "5":
         delete_student()

    elif choice == "6":
          student_statistics()

    elif choice == "7":
          sort_students()
    elif choice == "8":
          save_records()
    elif choice == "9":
          load_records()
    elif choice == "10":
        print("\nThank you for using Smart Student Record Manager!")
        print("Project Completed Successfully.")
        break

    else:
        print("\nInvalid Choice! Please enter a number between 1 and 10.")

    input("\nPress Enter to continue...")