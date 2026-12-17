'''Given keys = ['a', 'b', 'c'] and values = [1, 2, 3], create a dictionary
from them using zip().'''

keys = ['a', 'b', 'c']
values = [1, 2, 3]
d=dict(zip(keys,values))
print(d)