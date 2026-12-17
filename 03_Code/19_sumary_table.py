import duckdb

STATION = "Laurier / St-Denis"

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = con.execute("""
SELECT
    hour(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS hr,
    COUNT(*) AS n
FROM trips_raw
WHERE STARTSTATIONNAME = ?
  AND ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY hr
""", [STATION]).fetchall()

arrivals = con.execute("""
SELECT
    hour(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0))) AS hr,
    COUNT(*) AS n
FROM trips_raw
WHERE ENDSTATIONNAME = ?
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY hr
""", [STATION]).fetchall()

dep = dict(departures)
arr = dict(arrivals)

morning = 0
evening = 0
annual = 0

for hour in range(24):
    net = arr.get(hour, 0) - dep.get(hour, 0)
    annual = annual + net
    if 5 <= hour <= 8:
        morning = morning + net
    if 16 <= hour <= 18:
        evening = evening + net

print(STATION)
print("Morning net (5:00-8:59 am):", morning)
print("Evening net (4:00-6:59 pm):", evening)
print("Annual net:", annual)