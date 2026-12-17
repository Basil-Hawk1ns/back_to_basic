'''Take a list of numbers as input and print the frequency of each number
using a dictionary (no list.count()).'''


list1=list(map(int,input("enter element of list as space seperated values : ").split()))
d={}
for number in list1:
    if number not in d:
        d[number]=1
    else:
        d[number]+=1
print(d)