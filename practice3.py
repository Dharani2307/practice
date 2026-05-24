import random
name=input("Enter the name of the persons:")
na=name.split(',') #splitting the names based on the comma(,) so we can convert from str to int for the calculation/length
choice=random.randint(0,len(na))# print the random number/ name to the user
print(f"{na[choice]} pays the bill")