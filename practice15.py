no=input("Enter value to find largest number:")
num=no.split()
count=0
for i in num:
    count+=1
print(count)
for i in range(0,count):
    num[i]=int(num[i])
print(no)
maxi=num[0]
for i in num:
    if i>maxi:
        maxi=i
print(f"Maximum number {maxi}")

