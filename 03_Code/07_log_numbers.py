import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

query = """
SELECT
    (SELECT COUNT(*) FROM trips_raw) AS raw_rows,
    (SELECT COUNT(*) FROM trips_raw WHERE ENDSTATIONNAME IS NULL) AS missing_end_station,
    (SELECT COUNT(*) FROM trips_clean) AS clean_rows,
    (SELECT MIN(start_local) FROM trips_clean) AS first_trip,
    (SELECT MAX(start_local) FROM trips_clean) AS last_trip,
    (SELECT COUNT(DISTINCT start_station) FROM trips_clean) AS start_stations
"""

print(con.execute(query).df().T.to_string(header=False))