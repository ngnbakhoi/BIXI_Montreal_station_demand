import math
import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

rows = con.execute("""
SELECT
    STARTSTATIONNAME,
    COUNT(*) AS trips,
    ROUND(AVG(STARTSTATIONLATITUDE), 6) AS avg_lat,
    ROUND(AVG(STARTSTATIONLONGITUDE), 6) AS avg_lon,
    ROUND(MIN(STARTSTATIONLATITUDE), 6) AS min_lat,
    ROUND(MAX(STARTSTATIONLATITUDE), 6) AS max_lat,
    ROUND(MIN(STARTSTATIONLONGITUDE), 6) AS min_lon,
    ROUND(MAX(STARTSTATIONLONGITUDE), 6) AS max_lon,
    MAX(STARTSTATIONARRONDISSEMENT) AS arrondissement
FROM trips_raw
WHERE STARTSTATIONNAME ILIKE '%union%' AND STARTSTATIONNAME ILIKE '%catherine%'
GROUP BY STARTSTATIONNAME
ORDER BY STARTSTATIONNAME
""").fetchall()

for row in rows:
    print(row)

if len(rows) == 2:
    lat1, lon1 = math.radians(rows[0][2]), math.radians(rows[0][3])
    lat2, lon2 = math.radians(rows[1][2]), math.radians(rows[1][3])
    a = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    meters = 2 * 6371000 * math.asin(math.sqrt(a))
    print("Distance between the two average locations (meters):", round(meters, 1))

con.close()