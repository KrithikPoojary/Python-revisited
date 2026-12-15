# function
def func1():
    print("Hello world")

func1()

# Suppose we are finding a average marks of 3 students in a list, and doing it multiple times is very difficult, but we are using function.
#this are arguements:

def marks(a,b,c):
    k = [a , b , c]
    sum_marks = sum(k)
    total_marks = len(k)
    average_marks = sum_marks / total_marks
    print(f"The average is {round(average_marks , 2)}")

marks(10 , 40 , 56)


# also we can give an defualt parameter.

def marks(a=33,b=55,c=98):
    k = [a , b , c]
    sum_marks = sum(k)
    total_marks = len(k)
    average_marks = sum_marks / total_marks
    print(f"The average is {round(average_marks , 2)}")


marks()

# Recursion 

# so recursion is a function that call it self

def  factorial(n):
    if n == 0 or n ==1 :
        return 1
    else:
        return n * factorial(n-1)
    



print(factorial(6))