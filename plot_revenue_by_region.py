import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales.csv")
revenue_by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

print(revenue_by_region)

fig, ax = plt.subplots(figsize=(8, 5))
revenue_by_region.plot(kind="bar", ax=ax, color="steelblue")
ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("chart.png", dpi=150)
print("Saved chart.png")
