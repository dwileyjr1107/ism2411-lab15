"""
ISM2411 Lab 15 
Name: Tony Wiley
Run it from the ism2411-lab15 folder with:  python3 aggregate.py
It reads data/clean_sales.csv and saves 4 charts into the charts folder.
"""
import matplotlib
matplotlib.use("Agg")   # save charts to files without opening windows

# 
# Setup
# Load the libraries and the clean data from Lab 14.
# 
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("charts", exist_ok=True)   # savefig needs this folder to exist

df = pd.read_csv("data/clean_sales.csv")
print("Columns in your file:", list(df.columns))
for col in ["region", "revenue", "order_date"]:
    if col not in df.columns:
        raise SystemExit(f"Your CSV has no '{col}' column. Send these column names to Claude: {list(df.columns)}")
df["order_date"] = pd.to_datetime(df["order_date"])   # parse dates so .dt works

print(df.shape)
print(df.head())

#
# Q1: Revenue by region (Seaborn version - see Exercise 5)
# Business question: Which region brings in the most total revenue?

region_rev = df.groupby("region")["revenue"].sum().reset_index()
region_rev = region_rev.sort_values("revenue", ascending=False)
print(region_rev)

# EXERCISE 5 - Seaborn version of Q1 (this replaces my original matplotlib bar chart).
# The matplotlib version I started with was:
#   plt.bar(region_rev["region"], region_rev["revenue"], color="steelblue")
# Difference I noticed: Seaborn took less code to look good. It handled the colors,
# spacing, and bar order for me, and the gridline style made the bars easier to compare.
# With matplotlib I had to pick colors myself.
plt.figure(figsize=(8, 5))
sns.set_style("whitegrid")
sns.barplot(data=region_rev, x="region", y="revenue", hue="region",
order=region_rev["region"], palette="Blues_r", legend=False)
