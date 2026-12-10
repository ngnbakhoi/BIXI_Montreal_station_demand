import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb", read_only=True)

query = """
WITH departures AS (
    SELECT start_station AS station, COUNT(*) AS departures
    FROM trips_clean
    WHERE hour(start_local) IN (16, 17, 18) AND isodow(start_local) <= 5
    GROUP BY start_station
),
arrivals AS (
    SELECT end_station AS station, COUNT(*) AS arrivals
    FROM trips_clean
    WHERE hour(end_local) IN (16, 17, 18) AND isodow(end_local) <= 5
    GROUP BY end_station
)
SELECT d.station, d.departures, a.arrivals, a.arrivals - d.departures AS net_arrivals
FROM departures d
JOIN arrivals a ON d.station = a.station
ORDER BY net_arrivals ASC
LIMIT 10
"""
print(con.execute(query).df().to_string(index=False))