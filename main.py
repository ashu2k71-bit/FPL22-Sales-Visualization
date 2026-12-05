import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

n = int(input())
records = []

for i in range(n):
    label, sales = input().split()
    records.append([label, float(sales)])

df = pd.DataFrame(records, columns=["Label", "Sales"])

plt.figure(figsize=(8, 5))
plt.plot(df.index, df["Sales"], marker="o")
plt.xticks(df.index, df["Label"])
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(x=df.index, y=df["Sales"], saturation=1)
plt.xticks(df.index, df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

total = df["Sales"].sum()
highest = df.loc[df["Sales"].idxmax()]

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {highest['Label']} {highest['Sales']:.2f}")
