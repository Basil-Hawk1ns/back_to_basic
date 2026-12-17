'''Given student = {'name': 'Amit', 'age': 20}, add a new key 'city', update
the value of 'age', and print the dictionary after each change.'''




student = {'name': 'Amit', 'age': 20}
student.update({"city":"Delhi"})
print(student)
student['age']=21
print(student)