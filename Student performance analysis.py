import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Ravi", "Sita", "Aman", "Bhavya"],
    "Maths": [80, 90, 70, 95],
    "Science": [85, 95, 75, 90],
    "English": [75, 85, 80, 95]
}

df = pd.DataFrame(data)

df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

print(df)

print("Class Average:", df["Average"].mean())

topper = df.loc[df["Average"].idxmax()]
print("Topper:", topper["Name"])

df.plot(x="Name", y="Average", kind="bar")
plt.title("Student Performance")
plt.ylabel("Average Marks")
plt.show()
