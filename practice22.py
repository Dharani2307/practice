def prime_no(number):
    is_prime=True
    if number==1:
        is_prime=False
    for i in range(2,number):
        if number%i==0:
            #print("Not a prime")
            is_prime=False
    if is_prime:
        print(f"{number} is a prime number")
    else:
        print(f"{number} not a prime number")

n=int(input("Enter the number that need to check whether it was a prime or not:"))
prime_no(n)


# or 

import math
def prime_no(number):
    is_prime=True
    if number==1:
        is_prime=False
    for i in range(2,math.ceil(number/2)+1):
        if number%i==0:
            #print("Not a prime")
            is_prime=False
    if is_prime:
        print(f"{number} is a prime number")
    else:
        print(f"{number} not a prime number")

n=int(input("Enter the number that need to check whether it was a prime or not:"))
prime_no(n)