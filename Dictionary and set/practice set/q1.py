# Write a program to create a dictionary of Hindi words with value of as
# their English translation. Provide user with an option to look it up.

hindi_dict = {
    "pani": "water",
    "roti": "bread",
    "ghar": "house",
    "kitab": "book",
    "dost": "friend",
    "suraj": "sun",
    "chand": "moon",
    "phool": "flower",
    "doodh": "milk",
    "vidhyalay": "school"
}


a = input("Enter the word you want to translate in english: ").lower()

print(f"The meaning of {a} in english is {hindi_dict[a]}")