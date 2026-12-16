# Write a program to read the text from a given file,
# poem.txt, and find out whether it contains the word twinkle.

with open('poem.txt' , "r") as f :
    a = f.readline()
    b = a.split()
    if "twinkle" in b :
        print("Twinkle found")
    else:
        print('Not found')

