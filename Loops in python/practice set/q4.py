# Write a program to find whether a given number is prime or not. 

a =  int(input("Enter the number: "))

for i in range( 2 , a):
    if a%i == 0:
        print(f"{a} is not a prime number.")
        break
    else:
        print(f"{a} is a prime number.")
        break