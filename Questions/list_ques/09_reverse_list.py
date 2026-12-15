# Take a list of numbers as input and print the elements in reverse order without changing the original list.



l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
print(l[::-1])