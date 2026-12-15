# Take a list of numbers as input and print the second-largest distinct value.


l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
print(sorted(set(l),reverse=True)[1])