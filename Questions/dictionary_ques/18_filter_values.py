'''Take marks as input and print only the subjects whose marks are at least 50.
Enter subject and marks as "subject:marks" pairs separated by spaces.'''


pairs = input("enter subject:marks pairs: ").split()
marks = {}

for pair in pairs:
    subject, value = pair.split(":")
    marks[subject] = int(value)

passed = {subject: value for subject, value in marks.items() if value >= 50}
print(passed)
