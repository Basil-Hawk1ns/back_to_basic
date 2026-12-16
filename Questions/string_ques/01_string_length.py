# Given text = 'Python is fun', print the number of characters in the string,
# including spaces.
text = 'Python is fun'
count_char=0
for i in text:
    if i:
        count_char+=1
print(count_char)