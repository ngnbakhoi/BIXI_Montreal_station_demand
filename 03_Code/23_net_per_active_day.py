import duckdb

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = con.execute("""
SELECT STARTSTATIONNAME,
       CAST(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS DATE) AS day,
       COUNT(*)
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY STARTSTATIONNAME, day
""").fetchall()

arrivals = con.execute("""
SELECT ENDSTATIONNAME,
       CAST(timezone('America/Montreal', to_timestamp(ENDTIMEMS / 1000.0)) AS DATE) AS day,
       COUNT(*)
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL
  AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY ENDSTATIONNAME, day
""").fetchall()

net = {}
days = {}

for name, day, n in departures:
    net[name] = net.get(name, 0) - n
    days.setdefault(name, set()).add(day)

for name, day, n in arrivals:
    net[name] = net.get(name, 0) + n
    days.setdefault(name, set()).add(day)

stations = []
for name in net:
    active = len(days[name])
    stations.append((name, net[name], active, net[name] / active))

eligible = [s for s in stations if s[2] >= 100]

print("Stations:", len(stations), "| with 100+ active days:", len(eligible))

print("\nTop 10 drains per active day:")
for s in sorted(eligible, key=lambda s: s[3])[:10]:
    print(s[0], "| net", s[1], "| days", s[2], "| per day", round(s[3], 1))

print("\nTop 10 gainers per active day:")
for s in sorted(eligible, key=lambda s: s[3], reverse=True)[:10]:
    print(s[0], "| net", s[1], "| days", s[2], "| per day", round(s[3], 1))

print("\nChecks:")
for s in stations:
    if s[0] in ("Laurier / St-Denis", "Berri / Cherrier",
                "Métro Mont-Royal (Utilités publiques / Rivard)"):
        print(s[0], "| net", s[1], "| days", s[2], "| per day", round(s[3], 1))