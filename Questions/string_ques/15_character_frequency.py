# Given text = 'banana', create and print a dictionary containing the
# frequency of each character.
text = 'banana'
d={}
for i in text:
    if i not in d:
       d[i]=1
    else:
        d[i]+=1
print(d)