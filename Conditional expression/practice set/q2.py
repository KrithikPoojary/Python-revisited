# Write a program to find out whether a student has passed or failed
# if it require a total of 40% and at least 33% in each subject to pass.
# Assume 3 subjects and take marks as a input from the user.

phy = int(input("Enter the marks of student in phy: "))
chem = int(input("Enter the marks of student in chem: "))
maths = int(input("Enter the marks of student in maths: "))

stu_total = ((phy + chem + maths) / 300) * 100
# print(stu_total)

if chem>33 and phy > 33 and maths>33:
    print("Student has cleared all the subject")
else:
    print("Student has failed")

if chem>33 and phy > 33 and maths>33 and stu_total >= 40:
    print(f"Student has passes!\nGot an {round(stu_total , 2)}%")
    
else:
    print("Better luck next time:)")