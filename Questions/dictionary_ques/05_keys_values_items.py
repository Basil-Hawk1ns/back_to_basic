'''Given student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}, print all
keys, all values and all key-value pairs using keys(), values() and items().'''

student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}
_keys=student.keys()

_values=student.values()
_items=student.items()
print(f"all keys in dictionary : {_keys}")
print(f"all values in dictionary : {_values}")
print(f"all items in dictionary : {_items}")