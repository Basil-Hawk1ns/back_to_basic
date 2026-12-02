# Check whether a year is a leap year.


year=int(input("enter year : "))
if (year%4==0) or (year%4==0 and year%100!=0):
    print(year,"is leap year!")
else:
    print(year,"is not leap year!")