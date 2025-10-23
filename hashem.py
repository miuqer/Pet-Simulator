def age (years,months,days):
    year = 1404-years
    month= 8 - months
    day=days
    if month<0:
        month=month*(-1)            
    print(f"your are {year} years and {month} months and {day} days old")
year= int (input("enter year"))
month= int (input("enter month"))
day= int (input("enter day"))
age(year,month,day)
