'''Print the key associated with the maximum value in a dictionary.'''


marks = {"math": 88, "science": 95, "english": 82}
top_subject = max(marks, key=marks.get)

print(top_subject)
