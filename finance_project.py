import pandas as pd

# Load Dataset
df = pd.read_csv("Apple.csv")

# Display Information
print("Dataset Loaded Successfully!\n")

print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

print("\nMissing Values:")
print(df.isnull().sum())
import matplotlib.pyplot as plt

# Check if Date column exists
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])

# Plot Closing Price
plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['Close'])
plt.title("Apple Closing Stock Price")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.grid(True)
plt.show()
plt.figure(figsize=(12,6))
plt.bar(df['Date'], df['Volume'])
plt.title("Apple Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.grid(True)
plt.show()
print("\nHighest Closing Price:", df['Close'].max())
print("Lowest Closing Price:", df['Close'].min())
print("Average Closing Price:", df['Close'].mean())
import seaborn as sns

plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
print("\n===== PROJECT INSIGHTS =====")
print("1. Apple stock closing prices changed over time.")
print("2. Trading volume varied across different trading days.")
print("3. Correlation analysis shows relationships between stock variables.")
print("4. This analysis helps understand historical stock market behavior.")