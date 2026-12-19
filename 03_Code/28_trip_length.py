import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

# Number of trips for each whole minute of trip length
rows = con.execute("""
SELECT CAST((ENDTIMEMS - STARTTIMEMS) / 60000 AS INTEGER) AS minutes, COUNT(*) AS trips
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY minutes
ORDER BY minutes
""").fetchall()

total = sum(trips for minutes, trips in rows)

# Median: the minute where the running total passes half of all trips
running = 0
median = 0
for minutes, trips in rows:
    running += trips
    if running >= total / 2:
        median = minutes
        break

under_10 = sum(trips for minutes, trips in rows if minutes < 10)
under_30 = sum(trips for minutes, trips in rows if minutes < 30)
over_60 = sum(trips for minutes, trips in rows if minutes >= 60)

print("Median trip:", median, "minutes")
print("Under 10 minutes:", round(100 * under_10 / total, 1), "%")
print("Under 30 minutes:", round(100 * under_30 / total, 1), "%")
print("60 minutes or more:", round(100 * over_60 / total, 1), "%")

# Chart the first 60 minutes
chart_rows = [(minutes, trips) for minutes, trips in rows if minutes < 60]
minutes_list = [m for m, t in chart_rows]
trips_list = [t / 1000 for m, t in chart_rows]

plt.figure(figsize=(10, 5))
plt.bar(minutes_list, trips_list, color="steelblue")
plt.axvline(median, color="red", linestyle="--", label=f"Median: {median} min")
plt.title("Trip length (first 60 minutes)")
plt.xlabel("Trip length (minutes)")
plt.ylabel("Trips (thousands)")
plt.legend()
plt.tight_layout()
plt.savefig("trip_length.png", dpi=150)