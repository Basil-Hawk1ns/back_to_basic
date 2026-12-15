# Take a list of numbers as input and print each element on a separate line using a loop.


l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
for j in l:
    print(j,sep="/n")