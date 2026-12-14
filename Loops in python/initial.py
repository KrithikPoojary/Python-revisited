# while loop

i = 1

while i  < 11:
    print(f"Sr no:{i}")
    i+= 1

# if we have to while loop in list

l = [ "hello", "ran", 4 , 3624.3 , True , False , None ]

i = 0
while i < len(l):
    print(l[i])
    i += 1

# for loop

for i in range(11):
    print(i)


# thus we can use loops in iterates

# in strings

s = "krithik"

for i in s:
    print(i)

#in list

l =[ "naveen" , "puna" , 3,34.3,True , False , None] 
for i in l:
    print(i)


# in tuple

t= (23,3,3232,323,43,42,3)

for i in t:
    print(i)


# loop with else:

for i in l:
    print(i)
else:
    print("Execution done !")

# There are certain statements in loop 

# break 

for i in range(9999999):
    if i == 10:
        break
    print(i)

# continue

for i in range(4):
    if i == 2:
        continue
    print(i)

# pass

for i in l:
    pass
