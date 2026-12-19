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

