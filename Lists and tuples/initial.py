l = []
print(type(l))
l1 = [ 1 ,4 ,3 ,67 ,87 ,56 ,56 ,5 ,8,  86 , 4 ,5 , 3545 , 3,5 ]
l2= [ "krithik" , "naveen" , "sarvesh" , "manish" , "gauresh" ]

# methods is list

# 1) sort method
l1.sort()
print(l1)
# 2) reverse method
l1.reverse()
print(l1)
# 3) append method
l2.append("Sahil")
print(l2)
# 4) insert method
l1.insert(2 , 5)
print(l1)
# 5) pop method
l1.pop(0)
print(l1)
# 6) remove method
l2.remove("manish")
print(l2)
# 7) extend method 
l1.extend(l2)
print(l1)
# 8) index method
print(l1.index("krithik"))
# print(len(l1))


a = ()
print(type(a))

a =  (1 , 2,3,4,4,45,55,67,676)
# methods of tuples

# count method 
print(a.count(4))
# index method 
print(a.index(4))
# len method 
print(len(a))
# indexing method 
print(a[2])
# membership method 
print(2 in a)