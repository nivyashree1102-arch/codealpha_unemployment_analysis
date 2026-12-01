
# UNEMPLOYMENT ANALYSIS IN INDIA USING PYTHON

# 1. Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load datasets
df = pd.read_csv("Unemployment in India.csv")
df2 = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# 3. Data cleaning
df.columns = df.columns.str.strip()
df2.columns = df2.columns.str.strip()

df.drop_duplicates(inplace=True)
df2.drop_duplicates(inplace=True)

df.dropna(subset=[
    'Region', 'Date', 'Estimated Unemployment Rate (%)'
], inplace=True)

df2.dropna(subset=[
    'Region', 'Date', 'Estimated Unemployment Rate (%)'
], inplace=True)

df['Date'] = pd.to_datetime(
    df['Date'], dayfirst=True, errors='coerce'
)

df2['Date'] = pd.to_datetime(
    df2['Date'], dayfirst=True, errors='coerce'
)

df.dropna(subset=['Date'], inplace=True)
df2.dropna(subset=['Date'], inplace=True)

print("Data Cleaning Completed")
print("Dataset Shape:", df.shape)

# 4. Exploratory Data Analysis
print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nAverage Unemployment Rate:",
      round(df['Estimated Unemployment Rate (%)'].mean(), 2), "%")

# 5. Monthly Unemployment Trend
monthly = df.groupby(
    df['Date'].dt.to_period('M')
)['Estimated Unemployment Rate (%)'].mean()

monthly.index = monthly.index.to_timestamp()

plt.figure(figsize=(10, 5))
monthly.plot(marker='o')
plt.title("Monthly Unemployment Rate in India")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.grid()
plt.tight_layout()
plt.show()

# 6. COVID-19 Impact Analysis
pre_covid = df[df['Date'] < '2020-03-01']

covid = df[
    (df['Date'] >= '2020-03-01') &
    (df['Date'] <= '2020-06-30')
]

pre_rate = pre_covid[
    'Estimated Unemployment Rate (%)'
].mean()

covid_rate = covid[
    'Estimated Unemployment Rate (%)'
].mean()

increase = ((covid_rate - pre_rate) / pre_rate) * 100

print("\nPre-COVID Rate:", round(pre_rate, 2), "%")
print("COVID Rate:", round(covid_rate, 2), "%")
print("Percentage Change:", round(increase, 2), "%")

plt.figure(figsize=(7, 5))
plt.bar(
    ['Before COVID', 'During COVID'],
    [pre_rate, covid_rate]
)
plt.title("Impact of COVID-19 on Unemployment")
plt.ylabel("Unemployment Rate (%)")
plt.show()

# 7. Rural vs Urban Analysis
area = df.groupby('Area')[
    'Estimated Unemployment Rate (%)'
].mean()

plt.figure(figsize=(7, 5))
area.plot(kind='bar')
plt.title("Rural vs Urban Unemployment")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=0)
plt.show()

print("\nRural and Urban Analysis:")
print(area)

# 8. State-wise Unemployment Analysis
state = df.groupby('Region')[
    'Estimated Unemployment Rate (%)'
].mean().sort_values(ascending=False)

plt.figure(figsize=(11, 6))
state.plot(kind='bar')
plt.title("State-wise Unemployment Rate")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

print("\nHighest Unemployment State:", state.idxmax())
print("Lowest Unemployment State:", state.idxmin())

# 9. Second Dataset - Recovery Trend
monthly_recovery = df2.groupby(
    df2['Date'].dt.to_period('M')
)['Estimated Unemployment Rate (%)'].mean()

monthly_recovery.index = monthly_recovery.index.to_timestamp()

plt.figure(figsize=(10, 5))
monthly_recovery.plot(marker='o')
plt.title("Unemployment Trend During 2020")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.grid()
plt.tight_layout()
plt.show()
# 10. Final Result
print("\n========== PROJECT SUMMARY ==========")
print("Average Unemployment:", round(
    df['Estimated Unemployment Rate (%)'].mean(), 2), "%")
print("Before COVID:", round(pre_rate, 2), "%")
print("During COVID:", round(covid_rate, 2), "%")
print("Percentage Change:", round(increase, 2), "%")
print("Highest Unemployment State:", state.idxmax())
print("Lowest Unemployment State:", state.idxmin())
print("\nUNEMPLOYMENT ANALYSIS COMPLETED!")
