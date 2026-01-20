
# 1 & 2. Use for loop to print numbers 1–100
# Real-world example: Printing roll numbers of students
# -------------------------------------------------
print("1. Numbers from 1 to 100:")
for i in range(1, 101):
    print(i, end=" ")
print("\n")


# -------------------------------------------------
# 3. Use while loop for countdown timer
# Real-world example: Countdown before an event
# -------------------------------------------------
print("2. Countdown Timer:")
count = 5
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Go!\n")


# -------------------------------------------------
# 4. Implement break and continue
# Real-world example: Skipping unavailable items and stopping on error
# -------------------------------------------------
print("3. Break and Continue Example:")
for num in range(1, 11):
    if num == 3:
        continue   # skip number 3
    if num == 8:
        break      # stop loop at 8
    print(num)
print()


# -------------------------------------------------
# 5. Iterate over string characters
# Real-world example: Checking characters in a username
# -------------------------------------------------
print("4. Iterating over string characters:")
name = "Kumkum"
for ch in name:
    print(ch)
print()


# -------------------------------------------------
# 6. Generate multiplication table
# Real-world example: Learning tables for math practice
# -------------------------------------------------
print("5. Multiplication Table of 5:")
number = 5
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")
print()


# -------------------------------------------------
# 7. Use range with steps
# Real-world example: Printing even numbers
# -------------------------------------------------
print("6. Even numbers from 2 to 20:")
for i in range(2, 21, 2):
    print(i, end=" ")
print("\n")


# -------------------------------------------------
# 8. Combine loop with conditions
# Real-world example: Checking pass/fail of students
# -------------------------------------------------
print("7. Pass/Fail Check:")
marks = [45, 78, 32, 90, 60]

for mark in marks:
    if mark >= 40:
        print(mark, "Pass")
    else:
        print(mark, "Fail")
print()


# -------------------------------------------------
# 9. Real-world example using loops
# Example: Shopping cart total calculation
# -------------------------------------------------
print("8. Shopping Cart Total:")
prices = [199, 299, 149, 99]
total = 0

for price in prices:
    total += price

print("Total Bill Amount:", total)