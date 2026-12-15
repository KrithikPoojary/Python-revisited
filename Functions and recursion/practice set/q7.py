# Write a Python function to print a multiplication table of a given number.

def mul(n):
    for i in range(11):
        print(f'{n} X {i} = {n*i}')

mul(88)
