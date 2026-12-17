import pandas as pd

df = pd.read_csv("sales_data.csv")

print(df)
print(df.isnull().sum())
print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)
df["Customer"] = df["Customer"].fillna("Unknown")
df["Price"] = df["Price"].fillna(df["Price"].mean())
df["City"] = df["City"].fillna("Not Available")
print("\nCleaned Data:")
print(df)
df.to_csv("cleaned_data.csv", index=False)
print("Data Cleaning Completed Successfully!")
