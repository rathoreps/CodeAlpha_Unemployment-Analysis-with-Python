import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# loading datasets
df1 = pd.read_csv(r"C:\Users\prash\OneDrive\Desktop\archive (3)\Unemployment in India.csv")
df2 = pd.read_csv(r"C:\Users\prash\OneDrive\Desktop\archive (3)\Unemployment_Rate_upto_11_2020.csv")


df1.columns = df1.columns.str.strip()
df2.columns = df2.columns.str.strip()


df1['Date'] = pd.to_datetime(df1['Date'], dayfirst=True)
df2['Date'] = pd.to_datetime(df2['Date'], dayfirst=True)


df = pd.concat([df1, df2], ignore_index=True)



# Remove duplicate/unnecessary column
df = df.drop(columns=['Region.1'], errors='ignore')

# Remove rows with missing important values
df = df.dropna(subset=['Region', 'Date'])

# Fill missing Area values
df['Area'] = df['Area'].fillna('Unknown')


print("\nDataset Info:\n")
print(df.info())

print("\nFirst 5 rows:\n", df.head())

print("\nSummary Statistics:\n", df.describe())


plt.figure(figsize=(10,5))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', data=df)
plt.title("Unemployment Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=45)
plt.show()


plt.figure(figsize=(12,6))
sns.barplot(x='Region', y='Estimated Unemployment Rate (%)', data=df)
plt.title("Region-wise Unemployment Rate")
plt.xticks(rotation=90)
plt.show()


plt.figure(figsize=(6,4))
sns.barplot(x='Area', y='Estimated Unemployment Rate (%)', data=df)
plt.title("Urban vs Rural Unemployment")
plt.show()


covid = df[df['Date'].dt.year == 2020]

plt.figure(figsize=(10,5))
sns.lineplot(x='Date', y='Estimated Unemployment Rate (%)', data=covid)
plt.title("Unemployment During COVID-19 (2020)")
plt.xticks(rotation=45)
plt.show()


plt.figure(figsize=(8,5))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()


print("\nKey Insights:")
print("1. Unemployment rate increased sharply during COVID-19 (2020).")
print("2. Urban areas show higher unemployment variation than rural.")
print("3. Some regions consistently have higher unemployment.")
print("4. Labour participation rate affects unemployment trends.")