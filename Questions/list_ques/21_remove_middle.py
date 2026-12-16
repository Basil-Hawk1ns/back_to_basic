'''
Given the following list:
it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon']

Remove the middle IT company or companies.
'''


it_companies = ['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon',"a"]
lth=len(it_companies)//2
if len(it_companies)%2!=0:
    it_companies.pop(lth)
else:
    it_companies.pop(lth)
    it_companies.pop(lth-1)
print(it_companies)