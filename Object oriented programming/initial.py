# In oops there is class present 
# and the class is the blueprint for creating object

class employee:
    salary = 120000
    language = 'python' #This is class attribute.

a = employee()
a.language = 'java'     #This is instance attribute.
print(a.salary , a.language)


# Instance attribute take preference over the class attribute


class student():
    total_marks = 555
    stream = 'science'

    def stu(self):
        print(f"The marks of student is {self.total_marks} and his stream is {self.stream} ")

b = student()
b.stu()   #This prints actually student.stu(b) that take b as arguement . know will take self

#staticmethod

class animal():
    count = 4
    name = 'sheep'
    @staticmethod  #This method prints function without self parameter.
    def color():  #in this there is no use of self parameter.
        print("The color of sheep is white")

x = animal()
x.color()

#__init__ constructor (No need to call the function, called dunder method)

class patient():
    age = 34
    problem = 'diabetes'

    def __init__(self):
        print('Get well soon')

    def __init__(self, name , gender , height ):
        self.name = name
        self.gender = gender
        self.height = height

        print(f"The patient name is {self.name} , and the gender is {self.gender}")

z = patient('aman' , 'male' , 87.8)
