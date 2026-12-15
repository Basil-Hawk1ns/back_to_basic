# Take a list and a value as input, then print how many times the value occurs and whether it is present.



l = []
no_of_ele = int(input("enter no of element u want in list : "))
for i in range(no_of_ele):
    element = int(input("enter element : "))
    l.append(element)
value=int(input("enter a element u wanna search in list :"))
if value not in l:
    print(f"{value} is not present in the list! (Count: 0)")
else:
    print(f"{value} is present in the list and occurs {l.count(value)} time(s).")