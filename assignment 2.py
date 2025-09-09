## name: Jonathan Forss
## file name: assignment 2.py
## This app allows the user to enter a student's first name, last name, and GPA and will determine
## if they are on the Dean's List or Honor Roll.

last_name = input("Enter the student's last name or 'ZZZ' to quit: ")
while last_name != "ZZZ":
    first_name = input("Enter the student's first name: ")
    gpa = float(input("Enter the student's GPA: "))
    if gpa >= 3.5: print(first_name + " " + last_name + " is on the Dean's List")
    if gpa >= 3.25: print(first_name + " " + last_name + " is on the Honor Roll")
    last_name = input("Enter the student's last name or 'ZZZ' to quit: ")