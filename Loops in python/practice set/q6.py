# Write a program to calculate the factorial of a given number using for loop.

a = int(input("Enter the value: "))

sum = 1
for i in range(1 , a+1):
    sum *= i

print(sum)

