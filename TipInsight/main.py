"""
TipInsight: Restaurant Tips Analysis (BDA Mini Project)
Steps: Load -> Clean -> Explore -> Analyze -> Visualize -> Insights
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).parent
DATA_FILE = BASE / "data" / "tips.csv"
OUT_DIR = BASE / "output"
OUT_DIR.mkdir(exist_ok=True)

# ---------- 1. LOAD DATA ----------
df = pd.read_csv(DATA_FILE)
print("=== 1. DATA LOADED ===")
print("Shape (rows, columns):", df.shape)
print(df.head(), "\n")

# ---------- 2. DATA UNDERSTANDING & CLEANING ----------
print("=== 2. DATA INFO ===")
print(df.dtypes, "\n")
print("Missing values:\n", df.isnull().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# Feature engineering
df["tip_pct"] = (df["tip"] / df["total_bill"] * 100).round(2)
df["bill_per_person"] = (df["total_bill"] / df["size"]).round(2)

print("\n=== SUMMARY STATISTICS ===")
print(df[["total_bill", "tip", "tip_pct", "size"]].describe().round(2), "\n")

# ---------- 3. ANALYSIS ----------
print("=== 3. ANALYSIS ===")

by_day = df.groupby("day").agg(
    orders=("tip", "count"),
    total_revenue=("total_bill", "sum"),
    avg_tip=("tip", "mean"),
).round(2).sort_values("total_revenue", ascending=False)
print("Revenue by day:\n", by_day, "\n")

by_time = df.groupby("time")["tip_pct"].mean().round(2)
print("Avg tip % by meal time:\n", by_time, "\n")

by_smoker = df.groupby("smoker")["tip_pct"].mean().round(2)
print("Avg tip % smoker vs non-smoker:\n", by_smoker, "\n")

by_size = df.groupby("size")["total_bill"].mean().round(2)
print("Avg bill by party size:\n", by_size, "\n")

corr = df["total_bill"].corr(df["tip"])
print(f"Correlation (total_bill vs tip): {corr:.2f}\n")

# ---------- 4. VISUALIZATION ----------
fig, axs = plt.subplots(2, 2, figsize=(12, 9))
fig.suptitle("Restaurant Tips Analysis", fontsize=16, fontweight="bold")

by_day["total_revenue"].plot(kind="bar", ax=axs[0, 0], color="steelblue")
axs[0, 0].set_title("Total Revenue by Day")
axs[0, 0].set_ylabel("Revenue ($)")
axs[0, 0].tick_params(axis="x", rotation=0)

axs[0, 1].scatter(df["total_bill"], df["tip"], alpha=0.6, color="darkorange")
axs[0, 1].set_title(f"Bill vs Tip (corr = {corr:.2f})")
axs[0, 1].set_xlabel("Total Bill ($)")
axs[0, 1].set_ylabel("Tip ($)")

axs[1, 0].hist(df["tip_pct"], bins=20, color="seagreen", edgecolor="white")
axs[1, 0].set_title("Distribution of Tip %")
axs[1, 0].set_xlabel("Tip %")

df["time"].value_counts().plot(kind="pie", ax=axs[1, 1], autopct="%1.0f%%")
axs[1, 1].set_title("Lunch vs Dinner Orders")
axs[1, 1].set_ylabel("")

plt.tight_layout()
plt.savefig(OUT_DIR / "tips_analysis.png", dpi=150)
print("Chart saved to output/tips_analysis.png")

# ---------- 5. KEY INSIGHTS ----------
print("\n=== 4. KEY INSIGHTS ===")
print(f"1. Highest-revenue day: {by_day.index[0]}")
print(f"2. Average tip is {df['tip_pct'].mean():.1f}% of the bill.")
print(f"3. Bill and tip are strongly correlated ({corr:.2f}).")
print(f"4. Most orders are during: {df['time'].value_counts().idxmax()}")
print(f"5. Largest average bill is for party size: {by_size.idxmax()}")

df.to_csv(OUT_DIR / "tips_cleaned.csv", index=False)
print("Cleaned data saved to output/tips_cleaned.csv")
plt.show()
