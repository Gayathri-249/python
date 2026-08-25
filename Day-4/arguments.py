# -----------------------------------------
# Program: Types of Arguments
# -----------------------------------------

print("===== Function Arguments =====")


# Positional Arguments
def student(name, age):
    print("Name :", name)
    print("Age  :", age)


print("\nPositional Arguments")
student("Gayathri", 21)


# Keyword Arguments
print("\nKeyword Arguments")
student(age=22, name="Rahul")


# Default Arguments
def employee(name, department="AI Engineering"):
    print("Name       :", name)
    print("Department :", department)


print("\nDefault Arguments")
employee("Anjali")
employee("Kiran", "Machine Learning")


# Variable-Length Arguments (*args)
def add_numbers(*numbers):
    print("\nNumbers :", numbers)
    print("Sum =", sum(numbers))


add_numbers(10, 20, 30)
add_numbers(5, 10, 15, 20, 25)


# Keyword Variable-Length Arguments (**kwargs)
def display_info(**details):
    print("\nEmployee Details")

    for key, value in details.items():
        print(key, ":", value)


display_info(
    Name="Gayathri",
    Role="AI Engineer",
    Experience=2
)