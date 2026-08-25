# -----------------------------------------
# Program: Tuples
# -----------------------------------------

print("===== Tuples =====")

colors = ("Red", "Green", "Blue", "Black")

print("Tuple :", colors)

print("\nFirst Color :", colors[0])

print("Last Color :", colors[-1])

print("\nSlice :", colors[1:3])

print("\nLoop through Tuple")

for color in colors:
    print(color)

print("\nCount of Red :", colors.count("Red"))

print("Index of Blue :", colors.index("Blue"))

# Packing
student = ("Gayathri", 21, "AIML")

print("\nPacked Tuple :", student)

# Unpacking
name, age, branch = student

print("\nName :", name)
print("Age :", age)
print("Branch :", branch)
