# Given fruits = ('apple', 'banana', 'cherry', 'mango', 'orange'), print its
# length, the first item, the last item and the middle item.


fruits = ('apple', 'banana', 'cherry', 'mango', 'orange','papaya')
length=len(fruits)
middle_item=len(fruits)
print(f"first item ={fruits[0]}")
print((f"last item ={fruits[length-1]}"))
if length%2!=0:
    print(f"middle item in tuple = {fruits[length//2]}")
else:
    print(f"middle item in tuple = {fruits[length//2]} and {fruits[(length//2)-1]}")