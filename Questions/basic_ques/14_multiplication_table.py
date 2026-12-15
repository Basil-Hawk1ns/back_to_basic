# Print the multiplication table of a given number.


number=int(input("enter number whose table you want : "))
initial=0
for i in range(1,11):
    print(number,"X",i,"=",number*i)