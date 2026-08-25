# -----------------------------------------
# Program: Strings in Python
# -----------------------------------------

print("===== Strings in Python =====")

# Creating Strings
text = "AI Engineering"

print("Original String :", text)

# Indexing
print("\nFirst Character :", text[0])
print("Last Character :", text[-1])

# Slicing
print("\nFirst 2 Characters :", text[:2])
print("First 5 Characters :", text[:5])
print("Characters from Index 3 :", text[3:])
print("Middle Characters :", text[3:14])
print("Reverse String :", text[::-1])

# Loop through String
print("\nCharacters in String:")

for ch in text:
    print(ch)

# Length
print("\nLength of String :", len(text))