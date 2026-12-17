'''Given student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}, loop through
the dictionary and print each pair in the format "key -> value".'''


student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}
for key,values in student.items():
    print(key,values)