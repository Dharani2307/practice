#creating a bank account and depositing, withdrawn from that with oops concept
class bankaccount():
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self, amount):
        self.balance+=amount
        print(f"deposited {amount} in the account")
    def withdraw(self,amount):
        if amount>self.balance:
            print("not enough money to withdraw")
        else:
            self.balance-=amount
            print("Amt has been withdrawn")
    def __str__(self):
        return f"A/c name :{self.name} , balance:{self.balance} "
    

b=bankaccount("Rajan",600)
print(b)
b.deposit(500)
b.withdraw(1000)
b.withdraw(200)
