# Find the largest of three numbers.


first_no=int(input("enter first no : "))
second_no=int(input("enter second no : "))
third_no=int(input("enter third no : "))
lst=[first_no,second_no,third_no]
if lst[0]==lst[1]==lst[2]:
    print("all three numbers are equal!")
else:
    print(max(lst),"is the max of three number!")
