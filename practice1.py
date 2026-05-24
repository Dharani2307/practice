type=input("Enter the size of the pizza(S/M/L):")
bill=0
if(type=='s' or type=='S'):
    bill+=100
    print(f"the small prizza price was {bill}");
elif(type=='M' or type=='m'):
    bill+=200
    print(f"the medium pizza price {bill}");
else:
    bill+=300
    print(f"The large pizza price {bill}");
add=input("do you prefer to add peporani(Y/N)");
if(add=='y' or add=='Y'):
    if(type=='s' or type =='S'):
        bill+=30
        print(f"peporina added {bill}");
    else:
        bill+=50
        print(f"peporina added {bill}");
cheese=input("Do you prefer to add cheese:");
if(cheese=='y' or cheese=='Y'):
    bill+=20
    print(f"the total price of the prizza {bill}");
else:
    print(f"Total price of thhe prizza {bill}")


