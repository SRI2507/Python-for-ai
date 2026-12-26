import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os
# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
#print(data)

date_ex = data["daily"]

df = pd.DataFrame({
    "date":date_ex['time'],
    "max_temp":date_ex['temperature_2m_max'],
    "min_temp":date_ex['temperature_2m_min']
})

df_data = pd.to_datetime(df['date'])
plt.figure(figsize=(10,6))

plt.plot(df['date'],df['max_temp'],marker="*",label="max_temp")
plt.plot(df['date'],df['min_temp'],marker="*",label="min_temp")
plt.xlabel("date")
plt.ylabel("temperature_2C")
plt.title("Paris Weather - 7 days")
plt.legend()

#plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("weather.png")
plt.show()

if not os.path.exists("data"):
    os.makedirs("data")

df.to_csv("data/paris_weather.csv",index=False)
print("Data saved to /data/paris_weather.csv")
























