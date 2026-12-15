# Find the sum of the digits of a number.


number=int(input("enter a number : "))
l=[]
string_conv=str(number)
for i in string_conv:
    l.append(int(i))
print(sum(l))