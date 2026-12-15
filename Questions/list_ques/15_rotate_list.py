# Take a list and a number of positions as input, then rotate the list to the right.


l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
k = int(input("enter number of positions : "))

if len(l) == 0:
    print(l)
else:
    k = k % len(l)
    end = l[len(l)-k:]
    start = l[:len(l)-k]
    print(end + start)