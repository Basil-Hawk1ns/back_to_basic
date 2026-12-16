# Given csv = 'red,green,blue', split it into a list of colors, then join
# them with ' | ' and print the result.
csv = 'red,green,blue'
_list=csv.split(",")
_join="|".join(_list)
print(_join)