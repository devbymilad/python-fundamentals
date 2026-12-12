# Day 003 - Student Grade Calculator
# Author: Milad Salimi
# Date: December 12, 2026

print("=== Student Grade Calculator ===")

name = input("Enter your name: ")
grade = float(input("Enter your grade (0-30): "))

if grade < 0 or grade > 30:
    print("Invalid grade!")

elif grade >= 28:
    print("Excellent performance!")
    print("Status: Passed")

elif grade >= 24:
    print("Very good performance!")
    print("Status: Passed")

elif grade >= 18:
    print("Good performance!")
    print("Status: Passed")

else:
    print("Unfortunately, you failed.")
    print("Status: Failed")

print("Student:", name)
print("Program finished.")
