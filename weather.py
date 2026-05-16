import pandas as pd

# Create dataset
data = {
    'Date': ['01-01-2024', '02-01-2024', '03-01-2024', '04-01-2024', '05-01-2024'],
    'Temperature': [30, 32, 31, 29, 33],
    'Humidity': [65, 60, 70, 75, 55],
    'Rainfall': [0, 5, 2, 10, 0]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display dataset
print("Weather Data:\n")
print(df)

# Statistical summary
print("\nStatistical Summary:\n")
print(df.describe())

# Calculations
avg_temp = df['Temperature'].mean()
max_temp = df['Temperature'].max()
min_temp = df['Temperature'].min()
total_rain = df['Rainfall'].sum()

# Display results
print("\nAverage Temperature:", avg_temp)
print("Maximum Temperature:", max_temp)
print("Minimum Temperature:", min_temp)
print("Total Rainfall:", total_rain)