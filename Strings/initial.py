# Strings are immutable

a =  "krithik"
print(a[1:2])   # Slicing strings

# Slicing with skip value

print(a[0:7:3])

#There are Multiple functions upon strings

#len functions
print(len(a))
#endswith function
print(a.endswith("iik"))
# startswith function
print(a.startswith("kri"))
# 4) capitalize function
print(a.capitalize())
# 5) find function
print(a.find("o"))
# 6) count function
print(a.count("k"))
# 7) replace function 
print(a.replace("t" , "k"))
# 8) upper function 
print(a.upper())
# 9) lower function
l = "DS BFYUW EKVF"
print(l.lower())
# 10) strip function
c = "   df"
print(c.strip())
# 11) split funtction 
print(l.split())
# 12) join function 
s= "krithik" , "is" , "good" , "boy"
print("-".join(s))



print("kri\nthik" ,  "\"hello\"")
