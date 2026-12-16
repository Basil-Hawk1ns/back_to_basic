'''
Given:
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

Find the median age (the middle item, or the average of the two middle items),
the average age (sum divided by count), and the age range (maximum minus
minimum).

Then compare abs(minimum age - average age) and
abs(maximum age - average age) using the abs() method.
'''
import statistics


ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
lth_ages=len(ages)
average_ages=sum(ages)/len(ages)

median = statistics.median(ages)
age_range=max(ages)-min(ages)
d_min = abs(min(ages) - average_ages)
d_max = abs(max(ages) - average_ages)

print(f"average of ages = {average_ages}")
print(f"median of ages = {median}")
print(f"age range = {age_range}")
print("min distance from average:", round(d_min, 2))
print("max distance from average:", round(d_max, 2))