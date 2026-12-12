# Dictionary is the collection of key and value pair b

d =  {}
print(type(d))
marks = {
    "stu1" : 44 ,
    "stu2" : 88,
    "stu3" : 43
}

print(marks["stu1"])

# Methods in dictionany

# items
print(marks.items())
# 2) a.keys method
print(marks.keys())
# 3) a.list methods 
print(marks.values())
# 4) a.update methods 
marks.update({"stu3": 99})
print(marks)
# 5) .get method 
print(marks.get("stu1"))
# 6) .pop method 
marks.pop("stu1")
print(marks)
marks.popitem()    #will remove last element 
print(marks)
# 8) .clear method 
marks.clear()
print(marks)

# sets :

a =  set()
print(type(a))

s1 = {1,2,3,4,5,7,4,2,3,44,3,5,4}
s2 = {2,23,4,12,2,3,4,6,5,423,4,5,7,8,8,7,6,4}
s3 = {1,2,3,4,4,5,6,7,8,7,6,6,54,4,3,5,6,5,43,4,5}

# Those are some set methods

# add method 

s1.add(80)
print(s1)

# remove method

s1.remove(44)
print(s1)

# discard method 

s2.discard(423)
print(s2)

#pop method 

s2.pop()
print(s2)   #will pop first element


# clear method 

s3.clear()
print(s3)


# union method

s1.union(s2)
print(s1)

#intersection method 

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

common = set1.intersection(set2)
print(common)   # {4, 5}

# differnce method 

set1.difference(set2)
print(set1)