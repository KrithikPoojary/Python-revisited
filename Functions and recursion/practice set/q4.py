# Write a recursion function to calculate the sum of the first n natural number.

def sum(n):
    if n == 1  or n == 0:
        return 1
    else:
        return sum(n-1)+n

print(sum(2))