'''Create a nested dictionary for a student and print the student's name
and marks.'''


student = {
    "name": "Piyush",
    "details": {
        "age": 19,
        "marks": 97,
    },
}

print(student["name"])
print(student["details"]["marks"])
