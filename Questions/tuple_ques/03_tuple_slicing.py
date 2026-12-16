# Given fruits = ('apple', 'banana', 'cherry', 'mango', 'orange'), print the
# first 3 items, the last 3 items, every second item, and the tuple in reverse
# order, all using slicing.


fruits = ('apple', 'banana', 'cherry', 'mango', 'orange')
print(f"first three item : {fruits[:3:]}")
print(f"last three item : {fruits[-1:-4:-1]}")
print(f"every second item : {fruits[::2]}")
print(f"tuple in reverse order : {fruits[::-1]}")