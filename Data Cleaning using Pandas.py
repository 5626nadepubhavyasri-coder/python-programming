import pandas as pd

data = {
    "Name": ["Ravi", "Sita", None, "Ravi"],
    "Age": [20, 21, 22, 20],
    "Marks": [80, None, 75, 80]
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing names
df["Name"] = df["Name"].fillna("Unknown")

# Fill missing marks with the average
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nCleaned Data:")
print(df)
