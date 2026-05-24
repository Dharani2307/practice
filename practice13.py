list1=([0,1,0])
list2=([1,1,1])
list3=([2,2,2])
lists=[list1,list2,list3] # nested list
print(lists)
n=input("Enter the row and column value:")
row=int(n[0]) #used to convert from str to int
col=int(n[1])
rows=lists[row-1] #convert from value to index
rows[col-1]='x'
print(f"{list1}\n{list2}\n{list3}")
