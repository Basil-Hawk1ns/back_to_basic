# Check whether word1 = 'Listen' and word2 = 'Silent' are anagrams. Ignore
# letter case and spaces, then print True or False.
word1 = 'Listen'
word2 = 'Silent'
if set(word1.lower())==set(word2.lower()):
    print(True)
else:
    print(False)