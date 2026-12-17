'''Take a sentence as input and print how many times each word appears.'''

sentence=input("enter an sentence : ")
frequency_word={}
for word in sentence.split():
    if word not in frequency_word:
        frequency_word[word]=1
    else:
        frequency_word[word]+=1
print(frequency_word)