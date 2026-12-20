# Add a static method in problem 2 to greet the user with hello.

# Write a class calculator capable of finding a square, cube, and square root of a number.


class calculator():
    @staticmethod
    def greets():
        print("Hello , welcome to calculater.")
    def __init__(self , n):
        self.n = n
    def cube(self):
        a = self.n*self.n*self.n
        print(f"The cube of {self.n} is {a}")
    def square(self):
        b = self.n*self.n
        print(f"The square of {self.n} is {b}")
    def sq_root(self):
        c  = round(self.n**(1/2) , 2)
        print(f"The square_root of {self.n} is {c}")


x = calculator(2)
x.greets()
x.cube()
x.sq_root()
x.square()
