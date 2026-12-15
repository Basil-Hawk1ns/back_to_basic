# Take a list as input and create a new list with duplicates removed while preserving the original order.


l=[]
no_of_ele=int(input("enter no of element u want in list : "))
for i in range(1,no_of_ele+1):
    element=int(input("enter element : "))
    l.append(element)
l2=[]
for i in l:
    if i not in l2:
        l2.append(i)
print("old list : ",l)
print("new list after removing duplicates : ",l2)