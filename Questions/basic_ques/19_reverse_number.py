"""
Reverse a given number.
Example: 123 -> 321
"""


import string


number=int(input("enter a number : "))
s_tring=str(number)
print(int(s_tring[-1::-1]))
