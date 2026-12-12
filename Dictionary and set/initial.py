# Dictionary is the collection of key and value pair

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