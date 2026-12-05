import string
import random

charset = string.printable

password = ""

for i in range(0,10):
    if i == 4:
        char = '@'
        password+=char
        continue
    char = random.choice([c for c in charset if not c.isspace()])
    password+=char

print(password)
