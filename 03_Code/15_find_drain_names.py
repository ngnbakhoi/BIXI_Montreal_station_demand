import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

rows = con.execute("""
SELECT STARTSTATIONNAME, COUNT(*) AS departures
FROM trips_raw
WHERE STARTSTATIONNAME ILIKE '%mont-royal%'
   OR STARTSTATIONNAME ILIKE '%laurier%'
GROUP BY STARTSTATIONNAME
ORDER BY departures DESC
""").fetchall()

for row in rows:
    print(row)

con.close()