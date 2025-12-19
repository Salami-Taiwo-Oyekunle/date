import datetime
import calendar

input=int(input("Enter current date:"dd/mm/yy))
input2=int(input("Enter any date of choice:"))

if input2 > input:
    print("The second date is older than the current one")
else:
    print("The current date is older than the second date")
