import duckdb

STATION = "Métro Mont-Royal (Utilités publiques / Rivard)"

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = con.execute("""
SELECT
    hour(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS hr,
    isodow(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS dow,
    COUNT(*) AS n
FROM trips_raw
WHERE STARTSTATIONNAME = ?
  AND ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY hr, dow
""", [STATION]).fetchall()

arrivals = con.execute("""
SELECT
    hour(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0))) AS hr,
    isodow(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0))) AS dow,
    COUNT(*) AS n
FROM trips_raw
WHERE ENDSTATIONNAME = ?
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY hr, dow
""", [STATION]).fetchall()

net = {}

for hr, dow, n in arrivals:
    day_type = "weekend" if dow >= 6 else "weekday"
    net[(day_type, hr)] = net.get((day_type, hr), 0) + n

for hr, dow, n in departures:
    day_type = "weekend" if dow >= 6 else "weekday"
    net[(day_type, hr)] = net.get((day_type, hr), 0) - n

print(STATION)
print("hour | weekday net per day | weekend net per day")
for hr in range(24):
    weekday_per_day = round(net.get(("weekday", hr), 0) / 261, 1)
    weekend_per_day = round(net.get(("weekend", hr), 0) / 104, 1)
    print(hr, weekday_per_day, weekend_per_day)

con.close()