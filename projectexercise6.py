import os
#calculator using function
#reursion used in this 
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multip(a,b):
    return a*b
def div(a,b):
    return a/b

operation_func={
    "+":add,
    '-':sub,
    '*':multip,
    '/':div
}
def calculator():
    number1=int(input("Enter the first number:"))
    continue_iteration=True
    for operator in operation_func:
        print(operator)
    while continue_iteration: 
        opera=input("Enter the operator:")
        number2=int(input("Enter the next number:"))
        symbol=operation_func[opera]
        result=symbol(number1,number2)
        print(f"{number1} {opera} {number2} = {result}")
        go_on=input(f" Enter 'Y' to continue calculation  with {result} or 'N' to start again or 'X' to exit").lower()
        if go_on=='y':
            number1=result
        elif go_on=='n':
            continue_iteration=False
            os.system('cls')
            calculator()
        elif go_on=='x':
            continue_iteration=False
            print("completed")
calculator()