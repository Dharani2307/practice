# silent auction program
import os
def bidder(bidder_details): #ramesh:10000
    highest_price=0
    winner=""
    for bidders in bidder_details:
        price=bidder_details[bidders]
        if price>highest_price:
            highest_price=price
            winner=bidders
    print(f"The silent auction won by {winner} and the bidding amount is {highest_price}")

data={}
done=False
while not done:
    name=input("Enter your name:")
    bid_amt=int(input("Enter your bid value:"))
    data["name"]=bid_amt
    more_bid=input("Are there any more bid yes or no:").lower()
    if more_bid=='yes':
        os.system('cls')
    elif more_bid=='no':
        done=True
        bidder(data)
