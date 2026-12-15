# Check whether a character is a vowel or a consonant.


vowel=["a","e","i","o","u","A","E","I","O","U"]
character=input("enter a character : ")
if character in vowel:
    print(character,"is vowel!")
else:
    print(character,"is not vowel!")