'''Given student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}, print the
value of 'name' using [] and using get(). Then try a key that does not exist
with both, and with get() print a default value of 'not found'.'''




student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}
print(f"value of key name : {student['name']}")
print(f"value of key name : {student.get("name")}")
print(f"value of key unknown : {student.get("unknown","not found")}")
print(f"value of key unknown : {student["unknown"]}")