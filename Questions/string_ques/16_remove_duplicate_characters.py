# Given text = 'programming', create a string with duplicate characters
# removed. Keep each character's first occurrence and preserve the original
# order.
text = 'programming'
l=[]
for i in text:
    if i not in l:
        l.append(i)
_string="".join(l)
print(_string)