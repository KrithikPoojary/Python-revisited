# Write a program to greet all a person name stored in a list and which start with S.
a = ["Harry" , "Soham" , 'Sachin' , "Rahul"]

for i in a :
    if i.startswith("S"):
        print(f"Good morning {i}")
    else:
        continue