import random
chosen_no=random.randint(1,51)
print("Provide any number from 1 to 50")
level=input("choose the level ... easy or hard:").lower()

if level=='easy':
    print("10 attempts remain")

count=10
while count!=0:
    guess_no=int(input("Enter the number to check:"))
    if guess_no==chosen_no:
        print(f"you have guessed the correct number: {guess_no}")
    elif guess_no<=50:
        print("Too high, Guess again")
    elif guess_no>=25:
        print("Too low, Guess again")
    else:
        count-=1
        print(f"you have remaining of {count}")
        print("guess again")

        
if level=='hard':
    print("5 attempts remain")

count=5
while count!=0:
    guess_no=int(input("Enter the number to check:"))
    if guess_no==chosen_no:
        print(f"you have guessed the correct number: {guess_no}")
    elif guess_no<=50:
        print("Too high, Guess again")
    elif guess_no>=25:
        print("Too low, Guess again")
    else:
        count-=1
        print(f"you have remaining of {count}")
