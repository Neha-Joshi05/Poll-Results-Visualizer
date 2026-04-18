import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

n = 200

age_groups = ['18-24', '25-34', '35-44', '45-54', '55+']
genders = ['Male', 'Female', 'Non-binary']
tools = ['Python', 'Excel', 'R', 'Power BI', 'Tableau']
regions = ['North', 'South', 'East', 'West', 'Central']
feedbacks = [
    "Very useful and informative",
    "Could be improved",
    "Great experience overall",
    "Needs more features",
    "Highly recommended",
    "Average, nothing special",
    "Loved it, very helpful",
    "Too complex for beginners",
    "Simple and effective",
    "Would use again"
]

start_date = datetime(2024, 1, 1)
timestamps = [start_date + timedelta(days=random.randint(0, 120)) for _ in range(n)]

df = pd.DataFrame({
    'Timestamp': timestamps,
    'Age Group': np.random.choice(age_groups, n),
    'Gender': np.random.choice(genders, n),
    'Preferred Tool': np.random.choice(tools, n, p=[0.35, 0.25, 0.15, 0.15, 0.10]),
    'Satisfaction (1-5)': np.random.randint(1, 6, n),
    'Region': np.random.choice(regions, n),
    'Feedback': np.random.choice(feedbacks, n)
})

df = df.sort_values('Timestamp').reset_index(drop=True)
df.to_csv('data/poll_data.csv', index=False)
print("✅ poll_data.csv created with 200 rows!")
print(df.head())