'''Take words as input and group them by length using a dictionary.'''


words = input("Enter words separated by spaces: ").split()
groups = {}

for word in words:
    length = len(word)
    groups.setdefault(length, []).append(word)

print(groups)
