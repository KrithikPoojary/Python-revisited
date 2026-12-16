# read line upon the txt

with open("file.txt" , "r") as f:  #remember here r is by default
    print(f.readline())

# write line upon txt
p = "Bye world"
with open("file1.txt" ,"w") as f:
    print(f.write(p))

# append line upon txt
q = "Bye world"
with open("file.txt" , "a") as f :
    print(f.write("\n"+q))


