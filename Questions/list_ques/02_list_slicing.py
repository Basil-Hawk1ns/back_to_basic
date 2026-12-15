# Take a list of numbers as input and print the elements from a given start index to a given end index.



l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)

start_index = int(input("enter start index : "))
end_index = int(input("enter end index : "))

if 0 <= start_index <= end_index < len(l):
    print(l[start_index:end_index + 1])
else:
    print("out of range!")