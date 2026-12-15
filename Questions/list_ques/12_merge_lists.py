# Take two lists as input and create a third list containing both lists' elements in order.


l=[]
no_of_ele=int(input("enter no of element u want in first list : "))
for i in range(1,no_of_ele+1):
    element=int(input("enter element : "))
    l.append(element)
l2=[]
no_of_ele=int(input("enter no of element u want in second list : "))
for i in range(1,no_of_ele+1):
    element=int(input("enter element : "))
    l2.append(element)
l3=l+l2
print(l3)