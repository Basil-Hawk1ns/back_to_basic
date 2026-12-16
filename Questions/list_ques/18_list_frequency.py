# Take a list as input and print the frequency of each distinct value.


l = list(map(int, input("enter numbers separated by space : ").split()))

elements=sorted(set(l))
for i in elements:
    print(f"count of {i} in list is {l.count(i)}")