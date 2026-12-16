# Given sentence = 'Coding helps build useful skills', print the longest
# word. If multiple words tie for the longest, print the first one.
sentence = 'Coding helps build useful skills'
words = sentence.split()  # .split() already returns a list

longest_word = ""
for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print(longest_word)
# Output: Coding
