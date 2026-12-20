# Write a class with a class attribute A, create an object from it and set a directly using object.a
#  is equals to 0. Does this change the class attribute?


class change():
    a = 4

o = change()
print(o.a)        #prints class attribute bcos instance attribute is not present
o.a = 1
print(o.a)        #prints instance attribute bcos instance attribute is present
print(change.a)   # print tha class atribute becos it dost't change class attribute