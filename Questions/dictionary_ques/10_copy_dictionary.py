'''Given a = {'x': 1, 'y': 2}, make a real copy of the dictionary using
copy(). Then show that b = a does not make a copy by changing b and printing
a.'''


a = {'x': 1, 'y': 2}
b=a.copy()
print(b)
b=a
b["x"]=3
print(b)