import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

where = "ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000"

total, stations, avg_min = con.execute(f"""
SELECT COUNT(*), COUNT(DISTINCT STARTSTATIONNAME), AVG(ENDTIMEMS - STARTTIMEMS) / 60000
FROM trips_raw WHERE {where}
""").fetchone()

busiest_day = con.execute(f"""
SELECT strftime(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)), '%Y-%m-%d') AS d, COUNT(*)
FROM trips_raw WHERE {where}
GROUP BY d ORDER BY 2 DESC LIMIT 1
""").fetchone()

monthly = con.execute(f"""
SELECT strftime(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)), '%Y-%m') AS m, COUNT(*)
FROM trips_raw WHERE {where}
GROUP BY m ORDER BY m
""").fetchall()

busiest_month = max(monthly, key=lambda r: r[1])

print(f"Total trips: {total:,}")
print(f"Active stations: {stations:,}")
print(f"Average trip: {avg_min:.1f} minutes")
print(f"Busiest day: {busiest_day[0]} ({busiest_day[1]:,} trips)")
print(f"Busiest month: {busiest_month[0]} ({busiest_month[1]:,} trips)")

months = [r[0] for r in monthly]
counts = [r[1] / 1000000 for r in monthly]

plt.figure(figsize=(10, 5))
plt.bar(months, counts, color="steelblue")
plt.title("BIXI trips per month")
plt.ylabel("Trips (millions)")
plt.xlabel("Month")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("overview_monthly_trips.png", dpi=150)
print("Chart saved")
