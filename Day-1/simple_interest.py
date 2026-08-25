print("====== Simple Interest Calculator ======")

principal = float(input("Enter Principal Amount: "))
rate = float(input("Enter Rate of Interest: "))
time = float(input("Enter Time (in years): "))

simple_interest = (principal * rate * time) / 100

print("\n========== RESULT ==========")
print("Principal Amount :", principal)
print("Rate of Interest :", rate)
print("Time             :", time)
print("Simple Interest  :", simple_interest)