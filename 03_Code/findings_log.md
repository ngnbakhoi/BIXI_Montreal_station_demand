# Findings Log

## 2026-12-09

### Definitions
- Net arrivals = arrivals minus departures. Positive means a station receives more bikes than it sends out.
- Net % = net arrivals as a percentage of departures.
- Data: `trips_clean` (14,193,509 trips, 2025). See `data_quality_log.md`.
- Time-of-day queries use weekdays only (Monday to Friday), Montréal time. Departures are counted by start time, arrivals by end time.

### 1. Annual net, all trips: biggest drains
| Station | Departures | Arrivals | Net | Net % |
|---|---|---|---|---|
| Laurier / St-Denis | 95,826 | 74,903 | -20,923 | -21.8% |
| Berri / Cherrier | 52,017 | 32,790 | -19,227 | -37.0% |
| Métro Mont-Royal (Utilités publiques / Rivard) | 131,489 | 113,645 | -17,844 | -13.6% |
| Métro Sherbrooke (de Rigaud / Berri) | 56,060 | 39,251 | -16,809 | -30.0% |
| Parc Jeanne-Mance (monument sir George-Étienne-Cartier) | 48,660 | 32,755 | -15,905 | -32.7% |
| du Mont-Royal / Clark | 121,272 | 106,591 | -14,681 | -12.1% |
| Marmier / St-Denis | 39,980 | 26,178 | -13,802 | -34.5% |
| St-André / Cherrier | 34,954 | 22,231 | -12,723 | -36.4% |
| du Square Saint-Louis / Laval | 47,127 | 37,065 | -10,062 | -21.4% |
| Prince-Arthur / du Parc | 62,772 | 52,811 | -9,961 | -15.9% |

### 2. Annual net, all trips: biggest gainers
| Station | Departures | Arrivals | Net | Net % |
|---|---|---|---|---|
| Métro St-Laurent (de Maisonneuve / St-Laurent) | 46,932 | 73,962 | +27,030 | +57.6% |
| de la Commune / Place Jacques-Cartier | 53,067 | 78,023 | +24,956 | +47.0% |
| Square-Victoria (Viger / du Square-Victoria) | 31,502 | 53,811 | +22,309 | +70.8% |
| Complexe Desjardins (St-Urbain / René-Lévesque) | 27,913 | 49,903 | +21,990 | +78.8% |
| de la Commune / St-Sulpice | 44,582 | 60,207 | +15,625 | +35.0% |
| Ottawa / Young | 49,587 | 63,934 | +14,347 | +28.9% |
| Métro Papineau (Dorion / De Maisonneuve) | 48,663 | 62,029 | +13,366 | +27.5% |
| Peel / Notre-Dame | 27,227 | 40,039 | +12,812 | +47.1% |
| St-Urbain / de la Gauchetière | 17,644 | 30,279 | +12,635 | +71.6% |
| Berri / de Maisonneuve | 37,617 | 49,074 | +11,457 | +30.5% |

### 3. Weekday mornings (7:00 to 8:59 am): top 10 gainers
| Station | Departures | Arrivals | Net |
|---|---|---|---|
| Square-Victoria (Viger / du Square-Victoria) | 1,751 | 17,082 | +15,331 |
| Complexe Desjardins (St-Urbain / René-Lévesque) | 729 | 9,160 | +8,431 |
| Métro Peel (de Maisonneuve / Stanley) | 2,503 | 9,053 | +6,550 |
| McTavish / Sherbrooke | 1,226 | 7,559 | +6,333 |
| de Maisonneuve / Aylmer (ouest) | 361 | 6,278 | +5,917 |
| Cathcart / McGill College | 641 | 6,231 | +5,590 |
| St-Denis / Ste-Catherine | 1,085 | 6,620 | +5,535 |
| Peel / Notre-Dame | 1,302 | 6,666 | +5,364 |
| Union / Ste-Catherine | 296 | 4,969 | +4,673 |
| de Maisonneuve / Mansfield (sud-est) | 425 | 4,861 | +4,436 |

### 4. Weekday evenings (4:00 to 5:59 pm): top 10 losers
| Station | Departures | Arrivals | Net |
|---|---|---|---|
| McTavish / Sherbrooke | 12,566 | 5,667 | -6,899 |
| de Maisonneuve / Aylmer (ouest) | 8,964 | 3,571 | -5,393 |
| Métro Peel (de Maisonneuve / Stanley) | 13,043 | 7,745 | -5,298 |
| Square-Victoria (Viger / du Square-Victoria) | 10,031 | 4,939 | -5,092 |
| Robert-Bourassa / Ste-Catherine | 8,928 | 3,866 | -5,062 |
| Métro Mont-Royal (Utilités publiques / Rivard) | 20,040 | 15,029 | -5,011 |
| University / Milton | 9,147 | 4,247 | -4,900 |
| St-Dominique / St-Viateur (nord) | 4,787 | 511 | -4,276 |
| Queen / Wellington | 4,796 | 891 | -3,905 |
| Laurier / St-Denis | 13,490 | 9,726 | -3,764 |

### Observations (hypotheses, not proven)
- McTavish / Sherbrooke, de Maisonneuve / Aylmer and Métro Peel gain bikes in the morning and lose a similar number in the evening. This is consistent with a commute pattern.
- Square-Victoria gains +15,331 in the morning but loses only -5,092 in the evening window. The remaining outflow may fall outside 4 to 6 pm.
- Complexe Desjardins is a top morning gainer (+8,431) but is not among the top 10 evening losers.
- Métro Mont-Royal and Laurier / St-Denis are among both the annual and evening drains. They may be persistent drains rather than daily swings. Their morning numbers are not yet checked.
- St-Dominique / St-Viateur (nord) and Queen / Wellington receive very few evening arrivals (511 and 891), a shortfall of about 89% and 81% against departures.
- Several top drains share street names (Cherrier, St-Denis, Mont-Royal). Geographic clustering has not yet been checked on a map.

### Limitations
- Trip records show completed journeys only. A net imbalance does not prove a shortage or a full station.
- BIXI staff move bikes between stations, and these records cannot show that.
- The time windows (7 to 9 am, 4 to 6 pm) are my own choice. Other windows may change the ranking.
- Trips with no recorded end station (51,823) are excluded, so some arrivals may be missing from the net counts.

### Trips by hour (weekdays, all stations)
- Morning peak at 8 am (732,245 trips). Evening peak at 5 pm (1,115,757 trips), the busiest hour of the day.
- The 6 pm hour (912,773 trips) is outside the 4 to 5:59 pm evening window. Window to be widened to 4 to 6:59 pm.

### Evening window widened to 4:00 to 6:59 pm
- Top losers: McTavish / Sherbrooke (-9,352), Métro Peel (-7,237), Square-Victoria (-6,810), de Maisonneuve / Aylmer (-6,638), University / Milton (-5,878).
- New in top 10: Union / Ste-Catherine (-5,418), Ste-Catherine / Union (-5,257), Marmier / St-Denis (-5,064).
- Square-Victoria's evening loss is still well below its morning gain (+15,331).
- Check whether Union / Ste-Catherine and Ste-Catherine / Union are one station or two.
- Station check: Union / Ste-Catherine (-5,418 in the 4:00 to 6:59 pm window) and Ste-Catherine / Union are two separate stations about 42 m apart in Ville-Marie. They are not merged in the rankings. See data_quality_log.md for details.

### Square-Victoria, weekdays, hour by hour
- Weekday departures 27,415, arrivals 48,209, net +20,794 for the whole day.
- Morning (7:00 to 9:59 am) net: +23,126. Evening (4:00 to 6:59 pm) net: -6,810.
- Arrivals peak at 13,823 in the 8 am hour. Departures peak at 6,440 in the 5 pm hour.
- The evening outflow does not offset the morning inflow, even over the full day. Where the surplus bikes go cannot be seen in trip data (possible staff rebalancing or onward trips from other stations).

### McTavish / Sherbrooke, weekdays, hour by hour
- Weekday departures 47,824, arrivals 48,129, net +305 for the whole day.
- Morning (7:00 to 9:59 am) net: +10,537. Afternoon and evening (4:00 to 11:59 pm) net: -14,580.
- Hourly net turns negative from 2 pm. The biggest drain is the 5 pm hour (-4,012).
- Pattern: swing station. It fills in the morning and empties by evening, with no daily surplus.
- Contrast with Square-Victoria (+20,794 per weekday), which stays a net sink all day.¢

## Annual drains by hour (all days, 2025)

### Métro Mont-Royal (Utilités publiques / Rivard): net -17,844
- Gains in the morning: 5:00 to 8:59 net about +4,900 (peak 6:00 to 7:59).
- Drains from the afternoon: 3:00 to 6:59 pm about -7,900 (worst 4 pm, -3,178).
- Drains in the late evening: 8:00 to 11:59 pm about -10,000 (worst 9 pm, -2,962).
- Overnight 12:00 to 3:59 am about -3,300.
- Profile: persistent drain with a morning refill and a second, late-evening drain.

### Laurier / St-Denis: net -20,923
- Net is negative in 21 of 24 hours; only 3:00, 5:00 and 6:00 are slightly positive.
- No morning refill; 8 am is -1,554.
- Worst hour 5 pm (-2,953); 4:00 to 6:59 pm about -6,200; 8:00 to 10:59 pm about -5,200.
- Profile: persistent drain with no recovery window.

## Weekday vs weekend (avg net per day, 2025)

### Métro Mont-Royal (Utilités publiques / Rivard): weekday vs weekend (avg net per day, 2025)
- Weekday about -51 per day; weekend about -43 per day (sums of rounded hourly values).
- Weekday: refill 5:00 to 8:59 am about +16 (6 am +7.2, 7 am +6.8); worst hour 4 pm (-11.5), 5 pm -7.7; 8 pm to 11 pm about -29.
- Weekend: no commute refill (6 am +2.1); mid-morning gain at 9 am (+5.0) and 10 am (+3.2); 8 pm to 11 pm about -23.5; midnight to 3:59 am about -15.5 (weekday about -6).
- Interpretation: weekday swing pattern inside a net annual drain; heavier late-night departures on weekends.

### Laurier / St-Denis: weekday vs weekend (avg net per day, 2025)
- Weekday about -61 per day; weekend about -47 per day (sums of rounded hourly values).
- Weekday: sharp 8 am drain (-5.9) and 5 pm drain (-9.5); 7:00 to 9:59 pm about -4.7 to -5.6.
- Weekend: no morning spike (8 am -0.2); steady drain from 2 pm; peak 9 pm (-4.9).
- Overnight midnight to 2 am drains more on weekends (-2.0, -2.0, -1.1) than weekdays.
- Interpretation: weekday drain looks commute-linked; weekend drain suggests persistent leisure and evening departures.

Note: all-days annual totals include weekends and winter. Trips with no end station (51,823) are excluded.

## Seasonal results

Monthly net trip flow for 2025 (arrivals minus departures, trips under 24 hours, from `trips_raw`). Script: `18_drain_by_season.py`.

### Métro Mont-Royal (Utilités publiques / Rivard)
- The drain is concentrated from May to October. June to October account for about 88% of the annual net of -17,844. July to September alone account for about 60%.
- Net is about 12–16% of departures from May to October.
- July (-3,724) and August (-3,696) are the largest drains. January and February are near zero (-9 and -11).
- The station has no trips after November 11, 2025, so December shows 0 and November is a partial month. The cause is unknown and needs checking.

### Laurier / St-Denis
- The station loses trips in all 12 months. The annual net is -20,923.
- June to October account for about 74% of the drain. September is the largest month (-3,455).
- Net is about 18–24% of departures in every month, including winter (January -308, February -232, December -502).

### Comparison
- Mont-Royal is a May–October priority.
- Laurier is a year-round priority, strongest from June to September.

## Summary table: morning, evening and annual net

Net = arrivals minus departures, trips under 24 hours, from `trips_raw`. Script: `19_summary_table.py`.

| Station | Morning net (5:00-8:59 am) | Evening net (4:00-6:59 pm) | Annual net |
|---|---|---|---|
| Métro Mont-Royal (Utilités publiques / Rivard) | +4,902 | -6,780 | -17,844 |
| Laurier / St-Denis | -1,794 | -6,200 | -20,923 |

- Mont-Royal gains trips in the morning and loses them in the evening, so it behaves as a swing station.
- Laurier / St-Denis loses trips in both windows, so it behaves as a persistent sink.
- Most of each station's annual drain falls outside these two windows (Mont-Royal -15,966, Laurier -12,929).

### Map of top drains and gainers

Script: `20_map_top_stations.py` (output: `top_drains_gainers_map.html`)

- Mapped the 20 stations with the largest annual net loss (red) and the 20 with the largest net gain (blue). Circle size shows the size of the net.
- Net is arrivals minus departures, using the same filters as the earlier scripts.
- Drains cluster in the Plateau–Mont-Royal. The biggest are Laurier / St-Denis (-20,923), Berri / Cherrier (-19,227) and Métro Mont-Royal (-17,844).
- Gainers cluster downtown and in Old Montréal. The biggest are Métro St-Laurent (+27,030), de la Commune / Place Jacques-Cartier (+24,956) and Square-Victoria (+22,309).
- Bikes flow from the residential Plateau toward downtown and the Old Port.

![Map of top drains and gainers](../top_drains_gainers.png)

### Net per active day

Script: `23_net_per_active_day.py`

- Active day = a Montréal calendar day with at least one departure or arrival at the station. Stations with fewer than 100 active days (261 of 1,302) are excluded from the rankings.
- Annual net hides differences in how long a station was open. Berri / Cherrier (256 active days) loses 75.1 trips per day, the strongest drain, ahead of Laurier / St-Denis (-57.3, 365 days) and Métro Mont-Royal (-56.6, 315 days).
- Several Plateau drains with about 245 active days (Marmier / St-Denis, St-André / Cherrier, du Square Saint-Louis / Laval) rank higher per day than by annual net.
- Métro St-Laurent (+75.3) and de la Commune / Place Jacques-Cartier (+68.9) are the strongest gainers per day.
- Active days are counted with a fixed -5 hour offset from UTC, so trips near midnight in summer can fall on the neighbouring day.

## Next steps

- Plan the dashboard around the two station types: persistent sinks and swing stations.
- Redraw the drains and gainers map using net per active day instead of annual net.
- Look at the 302 stations that stopped before November 12, 2025, to see whether they share a season end date or a neighbourhood.
- Add a short note on data limits: trips over 24 hours are excluded, and active days use a fixed -5 hour offset from UTC.


