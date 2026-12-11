# Day 002 - Student Information System
# Author: Milad Salimi

name = input("Enter your name: ")
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))

age_next_year = age + 1
passed = gpa >= 18
graduation_age = age + 3

print("\n--- Student Information ---")
print("Name:", name)
print("Age:", age)
print("GPA:", gpa)
print("Age next year:", age_next_year)
print("Passed:", passed)
print("Graduation age:", graduation_age)
