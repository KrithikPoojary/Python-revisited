# Write a program to find the greatest of four number entered by the user.

a = int(input())
b = int(input())
c = int(input())
d = int(input())

if a>b and a>c and a >d:
    print(f"{a} is greater")
elif b>a and b>c and b >d:
    print(f"{b} is greater")
elif c > a and c>b and c > d:
    print(f"{c} is greater")
elif d>a and d>b and d > c:
    print(f"{d} is greater")
else:
    print("Something went wrong!")