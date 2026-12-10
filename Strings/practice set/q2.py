# Write a program to fill in a letter template given below with a name and date.
letter = '''
Dear <|name|>
You are selected!
<|Date|>
'''



print(letter.replace('<|name|>', "Krithik").replace("<|Date|>" , "2029 02 23") )