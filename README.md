# BIXI Montréal 2025: Where Does the Bike Network Get Out of Balance?

**Live app:** https://biximontrealstationdemand-m6wigo32ci6vidsfcfswhl.streamlit.app/

## The question

> **Which BIXI stations keep losing bikes, which keep gaining them, and what can BIXI do to fix the imbalance?**

To answer it, the project first looks at how Montréalers ride (when, how far and where to), and then at what those habits do to the stations.

## Answer in brief

Riding follows strong commuting patterns: toward métro stations in the morning and back in the evening, with sharp peaks. Bikes don't flow back evenly, so almost half of the stations (44.8%) end the year with fewer bikes and more than half (54.8%) end with extra. A handful of stations carry very large imbalances.

## Main findings

- Riders took 14.2 million trips in 2025.
- 583 of 1,302 stations (44.8%) lost bikes over the year, and 714 (54.8%) gained bikes.
- The largest drain is Laurier / St-Denis, which lost 20,923 bikes. The largest gainer is Métro St-Laurent, which gained 27,030.

## Key rider tendencies

- **Short, quick trips.** The median trip is 11 minutes, and 45.0% of trips are under 10 minutes.
- **Commuting peaks.** Weekday trips peak at 17:00, and weekend trips peak at 16:00.
- **Métro-linked flows.** Morning routes run to métro stations, and evening routes run back.
- **Cross-borough travel.** 46.9% of trips cross a borough line.

## Why the network gets out of balance

### Causes the data supports

- **One-way commuting flows.** Morning routes run to métro stations and evening routes run back. Stations at either end gain or lose bikes depending on the time of day, and the flow isn't perfectly symmetric.
- **Sharp demand peaks.** Many riders take bikes from the same stations at the same time, and stations empty faster than BIXI can restock them.
- **Short, one-way trips.** These are point-to-point rides, not round trips, so a bike rarely returns to where it started.
- **Cross-borough travel.** Bikes drift from the neighbourhoods riders leave toward the ones they arrive in.
- **Strong destination hubs.** Métro St-Laurent gained 27,030 bikes, which shows how much busy transit-linked stations pull bikes in.

### Possible causes to test

These are plausible but not shown by the current data.

- **Terrain.** Riders may prefer going downhill, and bikes may collect at the bottom of slopes.
- **Station capacity and placement.** Small stations in high-demand areas would run empty or full quickly.
- **Land use.** Stations near workplaces, universities or nightlife may attract trips at certain hours.
- **Seasonality.** The monthly pattern may change which stations drain or gain.

Testing these needs station-level hourly data, station capacity and elevation data.

## Recommendations

These come from the patterns above. Testing them would need hourly station-level data.

1. **Rebalance the worst stations first.** A few stations carry very large imbalances, such as Laurier / St-Denis (-20,923) and Métro St-Laurent (+27,030).
2. **Time the moves to the demand peaks.** Restock drain stations before the 17:00 weekday peak, and move bikes out of gainer stations after it.
3. **Use the métro commute pattern.** Move bikes from métro stations back toward residential areas, since the commute flow is a key driver of the imbalance.
4. **Add docks at chronic gainers.** Extra capacity would reduce the number of full stations.
5. **Encourage riders to rebalance.** Offer small incentives for ending trips at stations that tend to lose bikes.
6. **Monitor with the dashboard.** Use the "Explore a station" view to track stations of concern.

## The dashboard

1. **Overview:** headline numbers for the year.
2. **Rider tendencies:** trips by hour, trip length, top routes and trips between boroughs. A month filter applies to the hourly and trip-length charts.
3. **The problem: drains and gainers:** the share of stations that lose or gain bikes.
4. **Explore a station:** the net change in bikes over 2025 for any station you choose.

## Tools and why I used them

| Tool | Why |
|---|---|
| DuckDB | Runs fast SQL on millions of trip records on a laptop, without setting up a database server. |
| pandas | Reshapes and summarizes the results, such as net bike change per station and trips per hour. |
| Parquet and pyarrow | Store the precomputed results in small, fast files (about 0.4 MB in total), so the app doesn't need the full database. |
| matplotlib | Draws the charts shown in the dashboard. |
| Streamlit | Turns the analysis into an interactive web app with filters, and deploys free from GitHub. |

## Project structure

    BIXI_Montreal_Analysis/
    ├── README.md
    ├── requirements.txt            # packages the deployed app needs
    └── 03_Code/
        ├── app.py                  # Streamlit dashboard (main file for deployment)
        ├── 33_build_app_data.py    # builds the Parquet files from the trip data
        ├── data/
        │   ├── hourly.parquet          # trips by hour
        │   ├── trip_length.parquet     # trip-length distribution
        │   └── station_daily.parquet   # daily bikes in and out per station
        └── *.png                   # chart images shown in the dashboard

## Run locally

    pip install -r requirements.txt
    streamlit run 03_Code/app.py

## Data

Trip data comes from [BIXI Montréal open data](https://bixi.com/en/open-data) (2025 trip history), published under a Creative Commons Attribution 4.0 (CC BY 4.0) licence. Data © BIXI Montréal.
