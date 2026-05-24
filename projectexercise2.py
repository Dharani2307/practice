#generating a random password using range(),random and looping.
import random

letters = [ 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', '0', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'] 
numbers = ['0', '1', '2', '3', ' 4', '5', '6', '7', '8', '9'] 
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to password generator!")
n_letters=int(input("provide the letters that need to be present in password:"))
n_numbers=int(input("provide the numbers that need to be present in password:"))
n_symbols=int(input("provide the symbols that need to be present in password:"))

password=[]

for i in range(1,n_letters+1):
    letter = random.choice(letters) 
    password+= letter

for i in range(1,n_symbols+1):
    letter=random.choice(symbols)
    password+=letter

for i in range(1,n_numbers+1):
    letter=random.choice(numbers)
    password+=letter
#shuffle function from random
print(password)
random.shuffle(password)
passw=""
for z in password:
    passw+=z
print(passw)