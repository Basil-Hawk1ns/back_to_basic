'''Given student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}, take a key
as input and check whether it exists in the dictionary. If it does, print its
value, otherwise print a message.'''
student = {'name': 'Amit', 'age': 20, 'city': 'Delhi'}
_key=input("enter a key : ")

if _key in student:
    print(f"value of key {_key} is : {student.get(_key)}" )
else:
    print("key is not present in dictionary!")
