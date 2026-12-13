# A spam comment is defined as a text containing following keyword:
# make a lot of money, buy now, subscribe this, click this, 
# write a program to detect this spam.

p1 = "make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

a =  input("Enter comments: ").lower()

if p1 in a or p2 in a or p3 in a or p4 in a:
    print("Comment is spam")

else:
    print("Not spamm")