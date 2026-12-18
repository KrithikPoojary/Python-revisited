# A file containing a word donkey multiple times, you need to write a program which 
# replaces the word with hash ##### by updating the same file.

with open('donkey.txt') as f:
    a = f.read()

b = a.replace('donkey' , '#####')

with open('donkey.txt' , "w") as f:
    a = f.write(b)