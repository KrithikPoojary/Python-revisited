# create a class "programmer" for storing information of few programmer working at microsoft.

class progarmmer():
    company = 'microsoft'
    def __init__(self  , name , salary , id_no):
        self.name = name
        self.salary = salary
        self.id = id_no

        print(f"{self.name} work on {self.company} ,\n id_no is {self.id} and the salary is {self.salary}")

a = progarmmer('navi' , 79000 , 367547823)