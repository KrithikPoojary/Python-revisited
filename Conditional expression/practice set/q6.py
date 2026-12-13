# Write a program to calculate the grade of a
# student from his marks from the following scheme:
# 9 to 10 EX, 80 to 90 A, 70 to 80 B, 60 to 70 C, 50 to 60 D, below 50 F.

phy = int(input("Enter the marks of student in phy: "))
chem = int(input("Enter the marks of student in chem: "))
maths = int(input("Enter the marks of student in maths: "))

stu_total = ((phy + chem + maths) / 300) * 100


if chem>33 and phy > 33 and maths>33:
    print("Student has cleared all the subject")
else:
    print("Student has failed")

if chem>33 and phy > 33 and maths>33 and stu_total >= 40:
    print(f"Student has passes!\nGot an {round(stu_total , 2)}%")
    
else:
    print("Better luck next time:)")
if stu_total >=90 and stu_total < 100:
    print("Student has got \'EX\' grade")
elif stu_total >= 80 and stu_total < 90:
    print("Student has got \'A\' grade")
elif stu_total >= 70 and stu_total < 80:
    print("Student has got \'B\' grade")
elif stu_total >= 60 and stu_total <70:
    print("Student has got \'C\' grade")
elif stu_total >= 50 and stu_total < 60:
    print("Student has got \'D\' grade")
elif stu_total < 50:
    print("Student has got \'F\' grade")