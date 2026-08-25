with open("student.txt", "w") as file:
    file.write("Name: Gayathri\n")
    file.write("Branch: AIML\n")

with open("student.txt", "r") as file:
    print(file.read())