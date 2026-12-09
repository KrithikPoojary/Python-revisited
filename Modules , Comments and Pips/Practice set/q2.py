#Installing external module and performing some random operation .

#Pip intall pyjokes

import pyjokes

# One random joke (defaults: language="en", category="neutral")
print(pyjokes.get_joke())

# Choose a language and category
print(pyjokes.get_joke(language="en", category="chuck"))

