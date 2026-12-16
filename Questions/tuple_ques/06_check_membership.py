# Given colors = ('red', 'green', 'blue'), check whether 'green' and 'yellow'
# are in the tuple.

t=('green','yellow')
colors = ('red', 'green', 'blue')
for i in t:
    if i in colors:
        print(f"{i} is present in tuple colors!")
    else:
        print(f"{i} is not present in tuple colors!")