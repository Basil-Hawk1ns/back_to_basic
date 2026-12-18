'''Print the key associated with the minimum value in a dictionary.'''


marks = {"math": 88, "science": 95, "english": 82}
lowest_subject = min(marks, key=marks.get)

print(lowest_subject)
