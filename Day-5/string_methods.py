# -----------------------------------------
# Program: String Methods
# -----------------------------------------

print("===== String Methods =====")

text = "  hello python programming  "

print("Original :", text)

print("\nUpper :", text.upper())
print("Lower :", text.lower())
print("Title :", text.title())
print("Capitalize :", text.capitalize())
print("Swapcase :", text.swapcase())

print("\nStrip :", text.strip())
print("Left Strip :", text.lstrip())
print("Right Strip :", text.rstrip())

sentence = "Python is easy"

print("\nReplace :", sentence.replace("easy", "powerful"))

words = sentence.split()

print("Split :", words)

joined = "-".join(words)

print("Join :", joined)

print("\nFind :", sentence.find("Python"))
print("Index :", sentence.index("easy"))

print("Count of 'o' :", sentence.count("o"))

print("\nStartswith :", sentence.startswith("Python"))
print("Endswith :", sentence.endswith("easy"))

print("\nIs Alpha :", "Python".isalpha())
print("Is Digit :", "12345".isdigit())
print("Is Alnum :", "Python123".isalnum())
print("Is Space :", "   ".isspace())