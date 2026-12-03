import pandas as pd

df = pd.read_csv("students.csv")

print("Student Data:")
print(df)

print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])
