import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

result = con.execute("""
SELECT
    date_trunc('month', start_local) AS month,
    COUNT(*) AS trips,
    COUNT(DISTINCT CAST(start_local AS DATE)) AS days_with_trips,
    ROUND(COUNT(*) * 1.0 / COUNT(DISTINCT CAST(start_local AS DATE))) AS trips_per_day
FROM trips_clean
GROUP BY month
ORDER BY month
""").fetchall()

for row in result:
    print(row)

con.close()