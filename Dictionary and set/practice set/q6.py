# Create an empty dictionary. Allow 4 friends to enter their favorite language
# as their value and use key as their name. Assume that the name are unique.


d = {}

a = input("Enter your name: ")
l = input("Enter your language: ")
d.update({a : l})
b = input("Enter your name: ")
l1 = input("Enter your language: ")
d.update({b : l1})
c = input("Enter your name: ")
l2 = input("Enter your language: ")
d.update({c : l2})
e = input("Enter your name: ")
l4 = input("Enter your language: ")
d.update({e : l4})


print(d)


