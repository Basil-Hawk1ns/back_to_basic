# Check whether a number is a palindrome.

number=int(input("enter a number : "))
string_con=int(str(number)[::-1])
if number==(string_con):
    print("number is palindrome !")
else:
    print("number is not palindrome!")