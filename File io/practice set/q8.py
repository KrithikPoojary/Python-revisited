# Write a program to make copy of a txt file onto this .txt. 


with open('log.txt') as f:
    a = f.read()
with open('lol.txt' , 'w') as f:
    f.write(a)