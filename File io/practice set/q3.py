# Write a program to generate a multiplication table from 2 to 20 and 
# write it to a different file. Place this file in the folder for a 13-year-old.


for j in range(2 , 21):
    with open(f'{j}_table' , 'w') as f:
        for i in range(1 , 11):
            m = f"{j}x{i} = {j*i}\n"
            f.write(m)
            

