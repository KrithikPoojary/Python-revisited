# Write a Python function to remove a given word from a list and strip it at the same time.

def num(n):
    l = ["apple", "banana", "mango", "orange", "grape", "kiwi", "papaya"]
    l.remove(n)
    for i in l:
        print(i.strip())
    print(i)

num("apple")