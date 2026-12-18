# The game function in a program lets a user play a game and return 
# the score as an integer. You need to read a file high_score.txt,
# which is either blank or contains the previous high score. You need to write a program
# to update the high score whenever the game function breaks the high score.

import random


a = random.randint(1,100)

def game(a):
    print("In the game")
    with open('Hi_score.txt') as f:
        b = f.read()
        if b != "":
            b = int(b)
        else:
            b = 0
        
    print(f"Your score is {a}")
    if a > b:
        with open('Hi_score.txt' , 'w') as g:
            g.write(str(a))
            return a
game(a)




