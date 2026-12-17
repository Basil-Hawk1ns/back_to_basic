'''Given {'a': 1, 'b': 2, 'c': 3}, create a new dictionary where keys and
values are swapped.'''


d={'a': 1, 'b': 2, 'c': 3}
d2={}
for key,value in d.items():
    d2[value]=key
print(d2)