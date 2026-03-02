import pandas as pd
import random
from datetime import datetime, timedelta

# Number of rows
N = 1200   # (more than 1000 for safety)

# Hyderabad areas
areas = [
    "Madhapur", "Gachibowli", "Kukatpally", "LB Nagar",
    "Ameerpet", "Secunderabad", "Hitech City",
    "Mehdipatnam", "Dilsukhnagar"
]

vehicle_types = ["Bike", "Car", "Bus", "Truck", "Auto"]
severities = ["Minor", "Major", "Fatal"]
weather_conditions = ["Clear", "Rainy", "Fog"]

start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)

data = []

for i in range(1, N + 1):
    random_days = random.randint(0, (end_date - start_date).days)
    accident_date = start_date + timedelta(days=random_days)

    hour = random.choice(range(0, 24))
    minute = random.choice(range(0, 60))
    accident_time = f"{hour:02d}:{minute:02d}"

    record = {
        "accident_id": i,
        "date": accident_date.strftime("%Y-%m-%d"),
        "time": accident_time,
        "area": random.choice(areas),
        "vehicle_type": random.choice(vehicle_types),
        "severity": random.choices(
            severities, weights=[60, 30, 10], k=1
        )[0],
        "weather": random.choices(
            weather_conditions, weights=[70, 20, 10], k=1
        )[0]
    }

    data.append(record)

df = pd.DataFrame(data)

# Save dataset
df.to_csv("hyderabad_traffic_accidents_raw.csv", index=False)

# print("Dataset generated successfully!")
# print(df.head())
# print("Total rows:", len(df))


# print(df.tail())


df['date'] = pd.to_datetime(df['date'])
df['time'] = pd.to_datetime(df['time'], format='%H:%M').dt.time     
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.dayofweek.apply(lambda x: 'Weekend' if x > 4 else 'Weekday')

df=df.drop_duplicates()


# Severity ranking (useful for Power BI)
severity_map = {
    "Minor": 1,
    "Major": 2,
    "Fatal": 3
}
df['severity_level'] = df['severity'].map(severity_map)

# Save cleaned dataset
df.to_csv(
   "hyderabad_traffic_accidents_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully")
print("Total rows:", len(df))
print(df.head())