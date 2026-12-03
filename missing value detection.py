import pandas as pd

data = {
    "Name": ["Ravi", "Sita", "Aman"],
    "Age": [20, None, 22],
    "Marks": [80, 90, None]
}

df = pd.DataFrame(data)

print("Missing values:")
print(df.isnull())

print("\nMissing value count:")
print(df.isnull().sum())

print("\nTotal missing values:")
print(df.isnull().sum().sum())
