name1=input("Enter the name1:")
name2=input("Enter the name2:")
combine=name1+name2
a=combine.lower()
t=a.count("t")
r=a.count("r")
u=a.count("u")
e=a.count("e")
true=t+r+u+e
l=a.count("l")
o=a.count("o")
v=a.count("v")
e=a.count("e")
love=l+o+v+e
score=str(true)+str(love)
if(score>=str(95)):
    print(f"{score}love of each other")
elif(score>=str(75)):
    print(f"{score} perferct")
else:
    print(score)