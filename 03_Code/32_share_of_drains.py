import duckdb
import matplotlib.pyplot as plt

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

drains, gainers, total = con.execute("""
WITH arrivals AS (
    SELECT ENDSTATIONNAME AS stn, COUNT(*) AS n FROM trips_raw
    WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    GROUP BY stn
),
departures AS (
    SELECT STARTSTATIONNAME AS stn, COUNT(*) AS n FROM trips_raw
    WHERE STARTSTATIONNAME IS NOT NULL AND ENDSTATIONNAME IS NOT NULL
      AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
    GROUP BY stn
),
nets AS (
    SELECT COALESCE(a.n, 0) - COALESCE(d.n, 0) AS net
    FROM arrivals a FULL JOIN departures d ON a.stn = d.stn
)
SELECT COUNT(*) FILTER (WHERE net < 0),
       COUNT(*) FILTER (WHERE net > 0),
       COUNT(*)
FROM nets
""").fetchone()

print("Stations:", total)
print("Drains:", drains, f"({drains / total:.1%})")
print("Gainers:", gainers, f"({gainers / total:.1%})")

plt.figure(figsize=(6, 5))
plt.bar(["Drains", "Gainers"], [drains, gainers], color=["firebrick", "seagreen"])
plt.title("Stations that lose vs gain bikes over 2025")
plt.ylabel("Number of stations")
plt.tight_layout()
plt.savefig("share_of_drains.png", dpi=150)