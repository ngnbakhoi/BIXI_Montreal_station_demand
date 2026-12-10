import duckdb

csv_path = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/01_Raw_Data/DonneesOuvertes2025_010203040506070809101112.csv"
db_path = "/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb"

con = duckdb.connect(db_path)
con.execute("SET preserve_insertion_order = false")
con.execute(f"CREATE OR REPLACE TABLE trips_raw AS SELECT * FROM read_csv('{csv_path}')")

print(con.execute("SELECT COUNT(*) FROM trips_raw").fetchone())
con.close()