import duckdb

STATION = "Métro Mont-Royal (Utilités publiques / Rivard)"

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = con.execute("""
SELECT
    month(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS mth,
    COUNT(*) AS n
FROM trips_raw
WHERE STARTSTATIONNAME = ?
  AND ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY mth
""", [STATION]).fetchall()

arrivals = con.execute("""
SELECT
    month(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0))) AS mth,
    COUNT(*) AS n
FROM trips_raw
WHERE ENDSTATIONNAME = ?
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY mth
""", [STATION]).fetchall()

dep = dict(departures)
arr = dict(arrivals)

print(STATION)
print("Month  Departures  Arrivals     Net")
for m in range(1, 13):
    d = dep.get(m, 0)
    a = arr.get(m, 0)
    print(f"{m:>5}  {d:>10,}  {a:>8,}  {a - d:>6,}")

check = con.execute("""
SELECT
    MIN(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS first_trip,
    MAX(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0))) AS last_trip
FROM trips_raw
WHERE STARTSTATIONNAME = ?
""", [STATION]).fetchall()

print(check)