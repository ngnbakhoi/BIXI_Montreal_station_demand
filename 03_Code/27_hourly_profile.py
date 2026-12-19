import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

# Trips per date and hour, in Montreal local time
rows = con.execute("""
SELECT CAST(local_time AS DATE) AS day, hour(local_time) AS hour, COUNT(*) AS trips
FROM (
    SELECT timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS local_time
    FROM trips_raw
    WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
)
GROUP BY day, hour
""").fetchall()

weekday_trips = [0] * 24
weekend_trips = [0] * 24
weekday_dates = set()
weekend_dates = set()

for day, hour, trips in rows:
    if day.weekday() >= 5:
        weekend_trips[hour] += trips
        weekend_dates.add(day)
    else:
        weekday_trips[hour] += trips
        weekday_dates.add(day)

weekday_avg = [t / len(weekday_dates) for t in weekday_trips]
weekend_avg = [t / len(weekend_dates) for t in weekend_trips]

for hour in range(24):
    print(hour, round(weekday_avg[hour]), round(weekend_avg[hour]))

plt.figure(figsize=(10, 5))
plt.plot(range(24), weekday_avg, label="Weekday", color="steelblue", marker="o")
plt.plot(range(24), weekend_avg, label="Weekend", color="orange", marker="o")
plt.title("Average trips per hour of day")
plt.xlabel("Hour of day")
plt.ylabel("Average trips per hour")
plt.xticks(range(0, 24, 2))
plt.legend()
plt.tight_layout()
plt.savefig("hourly_profile.png", dpi=150)