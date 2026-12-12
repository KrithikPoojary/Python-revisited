# What will be the length of the following set? S
s = set()
s.add(20)
s.add(20.0)
s.add('20')


# 20.0 is by default 20 , viceversa of 1 is 1.0
print(len(s))