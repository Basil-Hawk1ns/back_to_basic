'''Sort a dictionary in descending order by its values and print the result.'''


marks = {"math": 88, "science": 95, "english": 82}
sorted_marks = dict(sorted(marks.items(), key=lambda item: item[1], reverse=True))

print(sorted_marks)
