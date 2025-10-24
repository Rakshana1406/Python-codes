import calendar
year=2024
month=10
print(calendar.month(year,month))
print(calendar.calendar(year))

is_leap=calendar.isleap(year)
print(f"{year} is a leap year: {is_leap}")
first_weekday, num_days = calendar.monthrange(year, month) 
print(f"First weekday: {first_weekday}, Number of days: {num_days}")
text_cal = calendar.TextCalendar(calendar.SUNDAY)
cal=text_cal.formatmonth(year,month)
print(cal)

from datetime import datetime,timedelta
now=datetime.now()
print(f"current date and time:{now}")
daypast=5
hourpast=3
minutepast=30
pasttime=now-timedelta(days=daypast,hours=hourpast,minutes=minutepast)
print(f"Past date and time (5 days, 3 hours, 30 minutes ago): {pasttime}")

import string
sentence = "hello world from python"  
capitalized= string.capwords(sentence)  
print(capitalized) 
