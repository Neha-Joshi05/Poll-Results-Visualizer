import pandas as pd

# Load raw data
df = pd.read_csv('data/poll_data.csv')

print("🔍 Raw Data Preview:")
print(df.head())
print(f"\nShape: {df.shape}")

# Step 1: Remove duplicates
df = df.drop_duplicates()
print(f"\n✅ After removing duplicates: {df.shape}")

# Step 2: Handle missing values
print("\n❓ Missing Values:")
print(df.isnull().sum())
df = df.dropna(subset=['Preferred Tool', 'Satisfaction (1-5)'])

# Step 3: Standardize text columns
df['Preferred Tool'] = df['Preferred Tool'].str.strip().str.title()
df['Gender'] = df['Gender'].str.strip().str.title()
df['Region'] = df['Region'].str.strip().str.title()
df['Age Group'] = df['Age Group'].str.strip()

# Step 4: Fix data types
df['Satisfaction (1-5)'] = pd.to_numeric(df['Satisfaction (1-5)'], errors='coerce')
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# Step 5: New features
df['Date'] = df['Timestamp'].dt.date
df['Month'] = df['Timestamp'].dt.strftime('%B')
df['Feedback Length'] = df['Feedback'].astype(str).apply(len)

# Step 6: Save cleaned data
df.to_csv('data/cleaned_poll_data.csv', index=False)

print("\n✅ Cleaned data saved to data/cleaned_poll_data.csv")
print(f"Final shape: {df.shape}")
print("\n📊 Summary:")
print(df.describe())