# Take a list of numbers as input and create separate lists of even and odd numbers.


l = list(map(int, input("enter numbers separated by space : ").split()))
odd=[i for i in l if i%2!=0]
even=[i for i in l if i%2==0]
