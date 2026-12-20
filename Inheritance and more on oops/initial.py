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