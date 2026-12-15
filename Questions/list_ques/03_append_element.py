# Take a list of numbers and a number as input, append the number, and print the updated list.


l = [1,2,3,4,5]
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
print(l)