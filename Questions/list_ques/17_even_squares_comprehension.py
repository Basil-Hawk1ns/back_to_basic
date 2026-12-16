# Take a list of numbers as input and create a new list containing the squares of its even elements using a list comprehension.


l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
new_list=[i*i for i in l]
print(new_list)