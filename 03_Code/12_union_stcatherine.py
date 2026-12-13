import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

print("START STATIONS")
start_rows = con.execute("""
SELECT
    start_station,
    COUNT(*) AS trips,
    MIN(CAST(start_local AS DATE)) AS first_day,
    MAX(CAST(start_local AS DATE)) AS last_day
FROM trips_clean
WHERE start_station ILIKE '%union%' AND start_station ILIKE '%catherine%'
GROUP BY start_station
ORDER BY start_station
""").fetchall()
for row in start_rows:
    print(row)

print("END STATIONS")
end_rows = con.execute("""
SELECT
    end_station,
    COUNT(*) AS trips,
    MIN(CAST(end_local AS DATE)) AS first_day,
    MAX(CAST(end_local AS DATE)) AS last_day
FROM trips_clean
WHERE end_station ILIKE '%union%' AND end_station ILIKE '%catherine%'
GROUP BY end_station
ORDER BY end_station
""").fetchall()
for row in end_rows:
    print(row)

con.close()