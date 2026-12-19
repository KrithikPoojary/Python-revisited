# In oops there is class present 
# and the class is the blueprint for creating object

class employee:
    salary = 120000
    language = 'python' #This is class attribute.

a = employee()
a.language = 'java'     #This is instance attribute.
print(a.salary , a.language)


# Instance attribute take preference over the class attribute



