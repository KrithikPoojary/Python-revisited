# Write a program to print the multiplication table of a given number using for loop.


a = int(input("Enter number: "))
for i in range(11):
    print(f"{a}X{i} = {a*i}")