'''
Given:
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

Sort the list and find the minimum and maximum age.
Add the minimum age and the maximum age to the list again.
'''


ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
max_age=max(ages)
min_age=min(ages)
ages.extend([min_age, max_age])
print(f"minimum age = {min_age}")
print(f"maximum age = {max_age}")
print(ages)