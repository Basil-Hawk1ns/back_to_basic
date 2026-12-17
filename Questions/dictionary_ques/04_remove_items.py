'''Given d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}, remove 'a' using pop(),
remove 'b' using del, remove the last item using popitem(), then remove
everything using clear(). Print the dictionary after each step.'''



d = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
d.pop('a')
print(d)
del d['b']
print(d)
d.popitem()
print(d)