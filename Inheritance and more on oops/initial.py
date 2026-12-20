# there are three type of inheritance.

# 1 - single inheritance
class employee:

    company = 'capgi'
    emp1 = 'jon'
    emp2 = 'sam'

class programmer(employee):
    lang1 = 'py'
    lang2 = 'java'
    def prof(self):
        print(f"{self.company} is the company where both {self.emp1} and {self.emp2} work\nWith the programming of {self.lang1} and {self.lang2}")


x = programmer()
# x.prof()

# 2 - multiple inheritance

class a:
    f = 1

class b:
    g = 2

class p(a , b):
    c = 3


x = p
print(x.f , x.g , x.c)

# multi-level inheritance

class q:
    s = 8
class w(q):
    f = 3
class e(w):
    l = 4

z = e
print(e.s , e.f , e.l)

# super method

class employee:
    company = "Toranto"
    name1 = "krithik"
    name2 = "sarvesh"
    salary_name1 = "12L"
    salary_name2 = "12k"
    color_name1 = "white"
    color_name2 = "black"
    def identity(self):
        print(f"The name of 1st employe in {self.company} is {self.name1}\nAnd 2nd employe is {self.name2}")
        print(f"The salary of {self.name2} is {self.salary_name2} and {self.name1} is {self.salary_name1}")
        print(f"Lol and tha color of {self.name2} is {self.color_name2}")
        print(f"Tha color of {self.name1} is {self.color_name1}")
    def __init__(self):
        print("constructor of employee-")
class number(employee):
    number1 = 9989821932
    number2 = 8104038738
    def __init__(self):
        super().__init__()    # here supper().__init__() class its parent constructor
        print("constructor of number-")
class programmer(number):
    language1 = "Python"
    language2 = "Javascript"
    def language(self):
        print(f"The language of {self.name1} is {self.language1} and {self.name2} is {self.language2}")
    def number(self):
        print(f"The number of {self.name1} is {self.number1} and {self.name2} is {self.number2}")
    def __init__(self):
        super().__init__()      # here supper().__init__() class its parent constructor
        print("constructor of language-")


# job = employee()
# job.identity()

skill = programmer()
skill.language()
skill.number()
skill.identity()



# classmethod



class ee:
    h = 77
    @classmethod
    def val(self):
        print(self.h)

m = ee
m.h = 55
m.val()