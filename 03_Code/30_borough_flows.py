import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

rows = con.execute("""
SELECT STARTSTATIONARRONDISSEMENT AS start_b,
       ENDSTATIONARRONDISSEMENT AS end_b,
       COUNT(*) AS trips
FROM trips_raw
WHERE STARTSTATIONARRONDISSEMENT IS NOT NULL
  AND ENDSTATIONARRONDISSEMENT IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY start_b, end_b
""").fetchall()

total = sum(n for _, _, n in rows)
within = sum(n for s, e, n in rows if s == e)
print(f"Total trips: {total:,}")
print(f"Stay within one borough: {within / total:.1%}")
print(f"Cross borough: {(total - within) / total:.1%}\n")

print("Top cross-borough flows")
cross = sorted([r for r in rows if r[0] != r[1]], key=lambda r: -r[2])[:10]
for s, e, n in cross:
    print(f"{n:>9,}  {s} -> {e}")

# Heatmap of the 8 busiest boroughs by trips started
start_totals = {}
for s, e, n in rows:
    start_totals[s] = start_totals.get(s, 0) + n
top_b = sorted(start_totals, key=start_totals.get, reverse=True)[:8]

grid = [[0] * len(top_b) for _ in top_b]
for s, e, n in rows:
    if s in top_b and e in top_b:
        grid[top_b.index(s)][top_b.index(e)] = n / 1000

fig, ax = plt.subplots(figsize=(9, 7))
im = ax.imshow(grid, cmap="Blues")
ax.set_xticks(range(len(top_b)), top_b, rotation=45, ha="right")
ax.set_yticks(range(len(top_b)), top_b)
ax.set_xlabel("End borough")
ax.set_ylabel("Start borough")
ax.set_title("Trips between boroughs (thousands, top 8 by trips started)")
for i in range(len(top_b)):
    for j in range(len(top_b)):
        ax.text(j, i, f"{grid[i][j]:.0f}", ha="center", va="center", fontsize=8)
fig.colorbar(im, label="Trips (thousands)")
plt.tight_layout()
plt.savefig("borough_flows.png", dpi=150)