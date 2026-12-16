# Given full_name = 'Ada Lovelace Byron', create and print the initials in
# the format 'A.L.B.'.
full_name = 'Ada Lovelace Byron'
word=full_name.split()
l=[]
for i in word:
    l.append(i[0])
_format=".".join(l)
print(_format,end=".")