words = ["donkey", "monkey", "idiot", "stupid", "fool", "dumb", "lazy"]

with open('q5.txt') as f:
    a = f.read()

for i in words:
    a = a.replace(i , '#'*len(i))

with open('q5.txt' , 'w') as g:
    g.write(a)