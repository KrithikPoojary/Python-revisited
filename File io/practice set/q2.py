# The game function in a program lets a user play a game and return 
# the score as an integer. You need to read a file high_score.txt,
# which is either blank or contains the previous high score. You need to write a program
# to update the high score whenever the game function breaks the high score.

import random

print("Run to get HI score")
a = random.randint(1,100)

def game(a):
    with open('Hi_score.txt', 'w') as f:
        b = f.readline()
        if a > b:
            c = f.write(a)
        else:
            pass

game(a)




