# COVID-19 Case Analysis

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
# Replace 'covid_data.csv' with your dataset file
df = pd.read_csv("covid_data.csv")

# Display first 5 rows
print(df.head())

# -----------------------------
# Total Cases by Country
# -----------------------------

country_cases = df.groupby('Country')['Confirmed'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
plt.bar(country_cases.index, country_cases.values)
plt.title("Top 10 Countries by COVID-19 Cases")
plt.xlabel("Country")
plt.ylabel("Confirmed Cases")
plt.xticks(rotation=45)
plt.show()

# -----------------------------
# Death Cases Over Time
# -----------------------------

date_deaths = df.groupby('Date')['Deaths'].sum()

plt.figure(figsize=(10,5))
plt.plot(date_deaths.index, date_deaths.values)
plt.title("COVID-19 Death Trend")
plt.xlabel("Date")
plt.ylabel("Deaths")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()

# -----------------------------
# Recovery Trend
# -----------------------------

recovered_cases = df.groupby('Date')['Recovered'].sum()

plt.figure(figsize=(10,5))
plt.plot(recovered_cases.index, recovered_cases.values)
plt.title("COVID-19 Recovery Trend")
plt.xlabel("Date")
plt.ylabel("Recovered Cases")
plt.xticks(rotation=45)
plt.grid(True)
plt.show()