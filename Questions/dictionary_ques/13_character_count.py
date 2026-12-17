'''Take a string as input and count how many times each character appears
using a dictionary.'''

_string=input("enter a string : ")
d={}
for i in _string:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
print(d)