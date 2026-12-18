# Write a program to find out whether a file is identical and matches the content of the another file.


with open('log.txt') as f:
    a = f.read()
with open('lol.txt' ) as f:
    b = f.read()

if a == b:
    print("matchs")
else:
    print("Not matchs")