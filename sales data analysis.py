import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Product": ["Laptop", "Phone", "Laptop", "Tablet", "Phone"],
    "Sales": [50000, 20000, 60000, 30000, 25000]
}

df = pd.DataFrame(data)

print("Total Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())

product_sales = df.groupby("Product")["Sales"].sum()

print("\nSales by Product:")
print(product_sales)

product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.ylabel("Total Sales")
plt.show()
