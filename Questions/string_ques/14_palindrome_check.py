# Check whether phrase = 'Never odd or even' is a palindrome. Ignore spaces
# and letter case, and print True or False.
phrase = 'Never odd or even'
if phrase==phrase[::-1].lower():
    print(f"yes {phrase} is palindrome !")
else:
        print(f"no {phrase} is not palindrome !")