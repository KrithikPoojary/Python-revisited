# Write a program to mine a log file and find out whether it contains Python

with open("log.txt") as i:
    b = i.read()

if "python" in b:
    print("The word python found")
else:
    print("The word python not found")