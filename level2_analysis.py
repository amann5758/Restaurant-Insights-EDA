"""Cognifyz Data Analysis Internship - LEVEL 2 (Tasks 1-4)
Run: python level2_analysis.py  (needs Dataset_.csv in same folder)
"""
import pandas as pd, numpy as np, matplotlib
from itertools import combinations
from collections import Counter
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset_.csv", encoding="utf-8-sig")
df.columns = df.columns.str.strip()
N = len(df)

# ---------------- Task 1: Restaurant Ratings ----------------
print("=" * 60, "\nTASK 1: RESTAURANT RATINGS\n" + "=" * 60)
bins = np.arange(0, 5.5, 0.5)
df["Rating range"] = pd.cut(df["Aggregate rating"], bins=bins, right=False, include_lowest=True)
rr = df["Rating range"].value_counts().sort_index()
t1 = pd.DataFrame({"Restaurants": rr, "Percentage (%)": (rr / N * 100).round(2)})
print(t1)
print("\nMost common range:", rr.idxmax(), f"({rr.max()} restaurants)")
unrated = (df["Aggregate rating"] == 0).sum()
print(f"Unrated (rating = 0): {unrated} ({unrated/N*100:.1f}%)")
rated = df[df["Aggregate rating"] > 0]
rr2 = pd.cut(rated["Aggregate rating"], bins=bins, right=False).value_counts().sort_index()
print("Most common range among rated restaurants only:", rr2.idxmax(), f"({rr2.max()})")
print(f"Mean rating (rated only): {rated['Aggregate rating'].mean():.2f}")
print(f"\nAverage votes per restaurant: {df['Votes'].mean():.2f} (median {df['Votes'].median():.0f})")
print(f"Average votes (rated restaurants only): {rated['Votes'].mean():.2f}")
t1.to_csv("level2_task1_rating_distribution.csv")
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
df["Aggregate rating"].plot.hist(bins=np.arange(0, 5.1, 0.25), ax=ax[0], color="#4C78A8", edgecolor="white")
ax[0].set_title("Distribution of Aggregate Ratings"); ax[0].set_xlabel("Aggregate rating")
rr.plot.bar(ax=ax[1], color="#F58518"); ax[1].set_title("Restaurants per 0.5 rating range"); ax[1].set_xlabel("")
plt.tight_layout(); plt.savefig("charts/l2_t1_ratings.png", dpi=150); plt.close()

# ---------------- Task 2: Cuisine Combination ----------------
print("\n" + "=" * 60, "\nTASK 2: CUISINE COMBINATION\n" + "=" * 60)
c = df.dropna(subset=["Cuisines"]).copy()
c["list"] = c["Cuisines"].apply(lambda s: sorted({x.strip() for x in s.split(",")}))
c["combo"] = c["list"].apply(lambda l: ", ".join(l))
multi = c[c["list"].str.len() > 1]
full = multi.groupby("combo").agg(Restaurants=("combo", "size"), Avg_Rating=("Aggregate rating", "mean")).round(2)
print("Most common exact combinations (2+ cuisines):\n", full.sort_values("Restaurants", ascending=False).head(10))
pair_cnt = Counter(p for l in multi["list"] for p in combinations(l, 2))
pairs = pd.DataFrame([{"Pair": " + ".join(p), "Restaurants": n,
                       "Avg_Rating": round(c[c["list"].apply(lambda l: p[0] in l and p[1] in l)]["Aggregate rating"].mean(), 2)}
                      for p, n in pair_cnt.most_common(15)])
print("\nMost common cuisine PAIRS:\n", pairs.to_string(index=False))
overall = df["Aggregate rating"].mean()
print(f"\nOverall mean rating: {overall:.2f}")
# rating analysis (combos with >= 20 restaurants, rated only for fairness)
pr = pd.DataFrame([{"Pair": " + ".join(p), "Restaurants": n,
                    "Avg_Rating_rated_only": round(c[(c["list"].apply(lambda l: p[0] in l and p[1] in l)) & (c["Aggregate rating"] > 0)]["Aggregate rating"].mean(), 2)}
                   for p, n in pair_cnt.items() if n >= 30]).sort_values("Avg_Rating_rated_only", ascending=False)
print("\nPairs (>=30 restaurants) ranked by avg rating (rated only):\n", pr.head(8).to_string(index=False))
print("...\n", pr.tail(4).to_string(index=False))
single = c[c["list"].str.len() == 1]["Aggregate rating"]; m = c[c["list"].str.len() > 1]["Aggregate rating"]
print(f"\nSingle-cuisine avg rating {single.mean():.2f} vs multi-cuisine {m.mean():.2f}")
print("Avg rating by number of cuisines:\n", c.groupby(c["list"].str.len().clip(upper=5))["Aggregate rating"].mean().round(2))
pairs.to_csv("level2_task2_top_pairs.csv", index=False); pr.to_csv("level2_task2_pair_ratings.csv", index=False)
fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))
pairs.head(10).set_index("Pair")["Restaurants"].sort_values().plot.barh(ax=ax[0], color="#4C78A8"); ax[0].set_title("Most common cuisine pairs")
pr.head(10).set_index("Pair")["Avg_Rating_rated_only"].sort_values().plot.barh(ax=ax[1], color="#54A24B"); ax[1].set_title("Highest-rated pairs (>=30 restaurants, rated only)"); ax[1].set_xlim(3, 4.2)
plt.tight_layout(); plt.savefig("charts/l2_t2_cuisine_combos.png", dpi=150); plt.close()

# ---------------- Task 3: Geographic Analysis ----------------
print("\n" + "=" * 60, "\nTASK 3: GEOGRAPHIC ANALYSIS\n" + "=" * 60)
g = df[(df["Latitude"].between(-90, 90)) & (df["Longitude"].between(-180, 180)) & ~((df["Latitude"] == 0) & (df["Longitude"] == 0))]
print(f"Valid coordinates: {len(g)} of {N} (dropped {N-len(g)} with 0,0 / invalid)")
fig, ax = plt.subplots(figsize=(13, 6.5))
sc = ax.scatter(g["Longitude"], g["Latitude"], c=g["Aggregate rating"], cmap="RdYlGn", s=6, alpha=.6)
plt.colorbar(sc, label="Aggregate rating"); ax.set_title("Restaurant locations worldwide (colour = rating)")
ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); plt.tight_layout(); plt.savefig("charts/l2_t3_world_map.png", dpi=150); plt.close()
cc = g["Country Code"].value_counts()
print("Share of mapped restaurants by country code:\n", (cc / len(g) * 100).round(1).head(5))
top = g["City"].value_counts().head(10); print("\nTop cities by restaurants:\n", top)
# zoom on India (country code 1) + density clusters
ind = g[(g["Country Code"] == 1) & g["Longitude"].between(68, 98) & g["Latitude"].between(6, 36)]
fig, ax = plt.subplots(1, 2, figsize=(14, 6))
ax[0].scatter(ind["Longitude"], ind["Latitude"], s=4, alpha=.4, color="#4C78A8"); ax[0].set_title("India - restaurant locations")
hb = ax[1].hexbin(ind["Longitude"], ind["Latitude"], gridsize=45, cmap="YlOrRd", bins="log", mincnt=1); plt.colorbar(hb, label="log10(count)"); ax[1].set_title("India - density hexbin")
plt.tight_layout(); plt.savefig("charts/l2_t3_india_density.png", dpi=150); plt.close()
# simple grid-based clustering (0.5 deg cells) to name hotspots
ind = ind.assign(cell=(ind["Latitude"] // 0.5).astype(int).astype(str) + "_" + (ind["Longitude"] // 0.5).astype(int).astype(str))
hot = ind.groupby("cell").agg(n=("cell", "size"), city=("City", lambda s: s.mode()[0]), lat=("Latitude", "mean"), lon=("Longitude", "mean"), rating=("Aggregate rating", "mean")).sort_values("n", ascending=False).head(8)
print("\nDensest ~50km grid cells in India:\n", hot.round(2))
# Delhi NCR local clusters by locality
ncr = g[g["City"].isin(["New Delhi", "Gurgaon", "Noida", "Faridabad", "Ghaziabad"])]
print("\nTop localities in Delhi NCR:\n", ncr["Locality"].value_counts().head(8))
fig, ax = plt.subplots(figsize=(8, 7)); 
sc = ax.scatter(ncr["Longitude"], ncr["Latitude"], c=ncr["Aggregate rating"], cmap="RdYlGn", s=6, alpha=.6); plt.colorbar(sc, label="rating")
ax.set_xlim(76.8, 77.7); ax.set_ylim(28.2, 28.95); ax.set_title("Delhi NCR - restaurant clusters"); plt.tight_layout(); plt.savefig("charts/l2_t3_delhi_ncr.png", dpi=150); plt.close()

# ---------------- Task 4: Restaurant Chains ----------------
print("\n" + "=" * 60, "\nTASK 4: RESTAURANT CHAINS\n" + "=" * 60)
nm = df["Restaurant Name"].str.strip()
cnt = nm.value_counts()
chains = cnt[cnt > 1]
print(f"Names appearing in >1 outlet (chains): {len(chains)}; outlets covered: {chains.sum()} ({chains.sum()/N*100:.1f}% of restaurants)")
ch = df.assign(name=nm)[nm.isin(chains.index)].groupby("name").agg(Outlets=("name", "size"), Avg_Rating=("Aggregate rating", "mean"), Avg_Votes=("Votes", "mean"), Total_Votes=("Votes", "sum"), Cities=("City", "nunique")).round(2)
print("\nLargest chains:\n", ch.sort_values("Outlets", ascending=False).head(10))
big = ch[ch["Outlets"] >= 5]
print(f"\nChains with >=5 outlets: {len(big)}")
print("Most popular (total votes):\n", big.sort_values("Total_Votes", ascending=False).head(8)[["Outlets", "Avg_Rating", "Total_Votes"]])
print("Highest rated:\n", big.sort_values("Avg_Rating", ascending=False).head(8)[["Outlets", "Avg_Rating", "Avg_Votes"]])
print("Lowest rated:\n", big.sort_values("Avg_Rating").head(5)[["Outlets", "Avg_Rating", "Avg_Votes"]])
non = df[~nm.isin(chains.index)]; cr = df[nm.isin(chains.index)]
print(f"\nChain outlets avg rating {cr['Aggregate rating'].mean():.2f}, avg votes {cr['Votes'].mean():.1f} | independents {non['Aggregate rating'].mean():.2f}, {non['Votes'].mean():.1f}")
print(f"Correlation outlets vs avg rating (chains>=3): {ch[ch.Outlets>=3][['Outlets','Avg_Rating']].corr().iloc[0,1]:.2f}")
ch.sort_values("Outlets", ascending=False).to_csv("level2_task4_chains.csv")
t = ch.sort_values("Outlets", ascending=False).head(10)
fig, ax = plt.subplots(1, 2, figsize=(14, 5.5))
t["Outlets"].sort_values().plot.barh(ax=ax[0], color="#4C78A8"); ax[0].set_title("Top 10 chains by outlets")
ax[1].scatter(big["Outlets"], big["Avg_Rating"], s=big["Avg_Votes"] / 2 + 10, alpha=.6, color="#E45756"); ax[1].set_xlabel("Outlets"); ax[1].set_ylabel("Avg rating"); ax[1].set_title("Chains (>=5 outlets): size vs rating (bubble = avg votes)")
plt.tight_layout(); plt.savefig("charts/l2_t4_chains.png", dpi=150); plt.close()
