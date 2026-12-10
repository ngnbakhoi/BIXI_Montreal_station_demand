import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

query = """
SELECT hour(start_local) AS hour, COUNT(*) AS trips
FROM trips_clean
WHERE isodow(start_local) <= 5
GROUP BY hour
ORDER BY hour
"""

print(con.execute(query).df().to_string(index=False))