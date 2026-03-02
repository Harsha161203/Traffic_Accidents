import pandas as pd

df = pd.read_csv(
    "data/processed/hyderabad_traffic_accidents_cleaned.csv"
)

with open("sql/insert_data.sql", "w") as file:
    for _, row in df.iterrows():
        sql = f"""
INSERT INTO hyderabad_traffic_accidents VALUES (
{row['accident_id']},
'{row['date']}',
'{row['time']}',
{row['hour']},
{row['month']},
'{row['area']}',
'{row['vehicle_type']}',
'{row['severity']}',
{row['severity_level']},
'{row['weather']}',
'{row['day_type']}'
);
"""
        file.write(sql)

print("SQL insert script created successfully")
