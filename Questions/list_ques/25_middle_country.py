'''
Given:
countries = ['Estonia', 'Finland', 'Iceland', 'Norway', 'Sweden',
             'Denmark', 'Germany', 'France', 'Italy']

Find the middle country or countries.
Test your solution with a list of 10 countries as well.
'''
countries = ['Estonia', 'Finland', 'Iceland', 'Norway', 'Sweden',
             'Denmark', 'Germany', 'France', 'Italy','India']

lth=len(countries)//2
if len(countries)%2!=0:
    print(f"middle country is : {countries[lth]}")
else:
    print(f"middle country is : {countries[lth]} and {countries[lth+1]}")
