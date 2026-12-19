import duckdb
import folium

con = duckdb.connect("/Users/ngn.ba.khoi/BIXI_Montreal_Analysis/04_Database/bixi.duckdb")

departures = con.execute("""
SELECT STARTSTATIONNAME, CAST(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS DATE), COUNT(*),
       AVG(STARTSTATIONLATITUDE), AVG(STARTSTATIONLONGITUDE)
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY 1, 2
""").fetchall()

arrivals = con.execute("""
SELECT ENDSTATIONNAME, CAST(timezone('America/Montreal', to_timestamp(STARTTIMEMS / 1000.0)) AS DATE), COUNT(*)
FROM trips_raw
WHERE ENDSTATIONNAME IS NOT NULL AND (ENDTIMEMS - STARTTIMEMS) <= 86400000
GROUP BY 1, 2
""").fetchall()

net, days, coords = {}, {}, {}

for name, day, n, lat, lon in departures:
    net[name] = net.get(name, 0) - n
    days.setdefault(name, set()).add(day)
    coords[name] = (lat, lon)

for name, day, n in arrivals:
    net[name] = net.get(name, 0) + n
    days.setdefault(name, set()).add(day)

stations = [(n, net[n] / len(days[n])) for n in net if len(days[n]) >= 100 and n in coords]
stations.sort(key=lambda s: s[1])

m = folium.Map(location=[45.52, -73.58], zoom_start=13, tiles="OpenStreetMap")

for name, per_day in stations[:20] + stations[-20:]:
    folium.CircleMarker(
        location=coords[name],
        radius=abs(per_day) / 5,
        color="red" if per_day < 0 else "blue",
        fill=True,
        tooltip=f"{name}: {per_day:+.1f} per day",
    ).add_to(m)

m.save("top_drains_gainers_per_day_map.html")
print("Map saved")