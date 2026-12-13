import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

for row in con.execute("DESCRIBE trips_raw").fetchall():
    print(row[0], row[1])

con.close()
