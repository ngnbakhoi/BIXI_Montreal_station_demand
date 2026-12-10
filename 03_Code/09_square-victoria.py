import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = """
SELECT hour(start_local) AS hour, COUNT(*) AS departures
FROM trips_clean
WHERE start_station = 'Square-Victoria (Viger / du Square-Victoria)'
  AND isodow(start_local) <= 5
GROUP BY hour
ORDER BY hour
"""

arrivals = """
SELECT hour(end_local) AS hour, COUNT(*) AS arrivals
FROM trips_clean
WHERE end_station = 'Square-Victoria (Viger / du Square-Victoria)'
  AND isodow(end_local) <= 5
GROUP BY hour
ORDER BY hour
"""

print(con.execute(departures).df().to_string(index=False))
print(con.execute(arrivals).df().to_string(index=False))