# rock, paper, scissor game using random
import random
user=int(input("Enter the value 0-rock,1-paper,2-scissor:"))
if user>2 or user<0:
    print("Enter the valid, you lose")
else:
    comp=random.randint(0,2)
    print(comp)
    if(user==comp):
        print(" it was a draw")
    elif user==0 and comp==2:
        print(" user win")
    elif( user==2 and comp==0):
        print("computer win")
    elif(user>comp):
        print(" user wins")
    elif(comp>user):
        print(" computer wins")