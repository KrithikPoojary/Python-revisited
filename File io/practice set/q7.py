# Write a program to find out the line number where Python is present from equation 6.

with open("log.txt") as i:
    b = i.readlines()
line = 1
for lines in b:
    if "python" in lines.lower ():
        print(f"The word python found in line {line}")
        break
    line += 1
else:
    print(f"The word python is not found")