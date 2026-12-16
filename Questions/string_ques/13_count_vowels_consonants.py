# Given text = 'Hello, World!', count and print the vowels and consonants.
# Ignore spaces and punctuation, and treat uppercase and lowercase letters
# the same.
text = 'Hello, World!'
vowels="aeiouAEIOU"
count_vowels=0
count_consonants=0
for i in text:
    if i in vowels:
        count_vowels+=1
    elif i.isalpha() and i.lower() not in vowels:
        count_consonants+=1
print(f"count of vowels : {count_vowels}")
print(f"count of consonent : {count_consonants}")