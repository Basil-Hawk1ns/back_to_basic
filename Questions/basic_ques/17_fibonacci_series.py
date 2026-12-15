# Print the first n terms of the Fibonacci series.


terms=int(input("enter how many terms u want of series : "))
a,b=0,1
for i in range(terms):
    print(a,end=" ")
    a,b=b,a+b