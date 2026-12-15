# Take a list of items as input and print the number of items.


l=[]
no_of_ele=int(input("enter no of element u want in list : "))
for i in range(1,no_of_ele+1):
    element=int(input("enter element : "))
    l.append(element)
print("no of elemenet in list : ",len(l))