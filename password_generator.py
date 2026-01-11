import random
import string

print("Welcome to Password Generator")

length = int(input("Enter the length of password: "))

letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

all_characters = letters + numbers + symbols

password = ""

for i in range(length):
    password = password + random.choice(all_characters)

print("Your generated password is:", password)
