from datetime import datetime, timedelta

data = datetime.now().date()
print(data)
day = data - timedelta(days=3)

date_format = day.strftime("%y-%m-%d")
print(day)
print(date_format)