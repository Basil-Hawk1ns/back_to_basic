# Given sentence = 'Python is easy to learn', count and print the number of
# words.
sentence = 'Python is easy to learn'
count_word=0
for i in sentence.split():
    if i in sentence:
        count_word+=1
print(count_word)