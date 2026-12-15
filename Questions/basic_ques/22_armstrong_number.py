# Check whether a number is an Armstrong number.

l=[]
number=int(input("enter an number:"))
no_of_dig=len(str(number))
str=str(number)
for i in str:
    l.append(int(str))