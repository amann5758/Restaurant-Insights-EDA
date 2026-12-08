"""Cognifyz Data Analysis Internship - LEVEL 1 (Tasks 1-4)
Run: python level1_analysis.py  (needs Dataset_.csv in same folder)
"""
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset_.csv", encoding="utf-8-sig")
df.columns = df.columns.str.strip()
N = len(df)
print(f"Rows: {N}, Columns: {df.shape[1]}")
print("Missing values:\n", df.isna().sum()[df.isna().sum() > 0], "\n")

# ---------------- Task 1: Top Cuisines ----------------
print("=" * 60, "\nTASK 1: TOP CUISINES\n" + "=" * 60)
cuis = df.dropna(subset=["Cuisines"]).copy()
cuis["Cuisine"] = cuis["Cuisines"].str.split(",")
cuis = cuis.explode("Cuisine")
cuis["Cuisine"] = cuis["Cuisine"].str.strip()
counts = cuis.groupby("Cuisine")["Restaurant ID"].nunique().sort_values(ascending=False)
top3 = counts.head(3)
t1 = pd.DataFrame({"Restaurants": top3, "Percentage (%)": (top3 / N * 100).round(2)})
print(t1, f"\n(Percentage is out of all {N} restaurants; a restaurant can serve several cuisines.)\n")
t1.to_csv("level1_task1_top_cuisines.csv")
top10 = counts.head(10)
ax = top10.sort_values().plot.barh(color="#4C78A8", figsize=(8, 5))
ax.set_title("Top 10 Cuisines by Number of Restaurants"); ax.set_xlabel("Restaurants")
plt.tight_layout(); plt.savefig("charts/l1_t1_top_cuisines.png", dpi=150); plt.close()

# ---------------- Task 2: City Analysis ----------------
print("=" * 60, "\nTASK 2: CITY ANALYSIS\n" + "=" * 60)
city_cnt = df["City"].value_counts()
print("City with most restaurants:", city_cnt.index[0], f"({city_cnt.iloc[0]})")
city = df.groupby("City").agg(Restaurants=("Restaurant ID", "count"),
                              Avg_Rating=("Aggregate rating", "mean")).round(2)
city.sort_values("Avg_Rating", ascending=False).to_csv("level1_task2_city_avg_rating.csv")
best = city.sort_values(["Avg_Rating", "Restaurants"], ascending=False)
print("\nHighest avg rating (all cities):\n", best.head(5))
big = city[city["Restaurants"] >= 20].sort_values("Avg_Rating", ascending=False)
print("\nHighest avg rating (cities with >= 20 restaurants, more reliable):\n", big.head(5))
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
city_cnt.head(10).sort_values().plot.barh(ax=ax[0], color="#F58518"); ax[0].set_title("Top 10 Cities by Restaurant Count")
big["Avg_Rating"].head(10).sort_values().plot.barh(ax=ax[1], color="#54A24B"); ax[1].set_title("Top 10 Avg Rating (cities with >=20 restaurants)")
ax[1].set_xlim(3, 5)
plt.tight_layout(); plt.savefig("charts/l1_t2_city.png", dpi=150); plt.close()

# ---------------- Task 3: Price Range Distribution ----------------
print("=" * 60, "\nTASK 3: PRICE RANGE DISTRIBUTION\n" + "=" * 60)
pr = df["Price range"].value_counts().sort_index()
t3 = pd.DataFrame({"Restaurants": pr, "Percentage (%)": (pr / N * 100).round(2)})
print(t3, "\n"); t3.to_csv("level1_task3_price_range.csv")
ax = pr.plot.bar(color=["#72B7B2", "#4C78A8", "#F58518", "#E45756"], figsize=(7, 5), rot=0)
for i, (v, p) in enumerate(zip(pr, t3["Percentage (%)"])):
    ax.text(i, v + 60, f"{p}%", ha="center")
ax.set_title("Distribution of Price Ranges (1 = cheapest, 4 = priciest)"); ax.set_xlabel("Price range"); ax.set_ylabel("Restaurants")
plt.tight_layout(); plt.savefig("charts/l1_t3_price_range.png", dpi=150); plt.close()

# ---------------- Task 4: Online Delivery ----------------
print("=" * 60, "\nTASK 4: ONLINE DELIVERY\n" + "=" * 60)
od = df["Has Online delivery"].value_counts()
print(f"Offer online delivery: {od['Yes']} restaurants = {od['Yes']/N*100:.2f}%")
avg = df.groupby("Has Online delivery")["Aggregate rating"].mean().round(3)
print("Average rating by online delivery:\n", avg)
rated = df[df["Aggregate rating"] > 0].groupby("Has Online delivery")["Aggregate rating"].mean().round(3)
print("Same, excluding unrated (0) restaurants:\n", rated)
pd.DataFrame({"Avg rating (all)": avg, "Avg rating (rated only)": rated, "Restaurants": od}).to_csv("level1_task4_online_delivery.csv")
fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
ax[0].pie(od, labels=od.index, autopct="%1.1f%%", colors=["#4C78A8", "#F58518"]); ax[0].set_title("Online delivery")
rated.plot.bar(ax=ax[1], color=["#4C78A8", "#F58518"], rot=0); ax[1].set_ylim(0, 5)
ax[1].set_title("Avg rating (rated restaurants)"); 
for i, v in enumerate(rated): ax[1].text(i, v + .05, f"{v:.2f}", ha="center")
plt.tight_layout(); plt.savefig("charts/l1_t4_online_delivery.png", dpi=150); plt.close()
