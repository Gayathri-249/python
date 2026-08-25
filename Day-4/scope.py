# -----------------------------------------
# Program: Variable Scope
# -----------------------------------------

print("===== Local and Global Scope =====")


# Global Variable
company = "OpenAI"


def show_company():
    print("Company :", company)


show_company()


# Local Variable
def student():
    name = "Gayathri"
    print("Student Name :", name)


student()


# Global Keyword
count = 0


def increment():
    global count
    count += 1
    print("Count =", count)


increment()
increment()
increment()