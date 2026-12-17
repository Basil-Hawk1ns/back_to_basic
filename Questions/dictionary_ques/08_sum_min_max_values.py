'''Given prices = {'pen': 10, 'book': 150, 'bag': 500, 'bottle': 80}, print
the number of items, the sum of all values, and the item with the highest and
lowest price.'''
from operator import itemgetter


prices = {'pen': 10, 'book': 150, 'bag': 500, 'bottle': 80}
no_of_items=len(prices)
max_item=max(prices.items(),key=itemgetter(1))
min_item=min(prices.items(),key=itemgetter(1))
sum_values=prices.values()
print(f"no of items :{no_of_items}")
print(f"item with maximum value :{max_item}")
print(f"item with minimum value :{min_item}")
print(f"sum of all values : {sum(sum_values)}")
