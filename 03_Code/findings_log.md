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

### Next steps
- Build one table with morning net, evening net and annual net for each station.
- Check the morning numbers for Métro Mont-Royal and Laurier / St-Denis.
- Map the top drains and gainers to confirm geographic clusters.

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

### Next steps
- Repeat the hour-by-hour check for Métro Mont-Royal and Laurier / St-Denis (annual drains).
- Check trips per month for gaps or unusually thin months.
- Plan the dashboard around the two station types: persistent sinks and swing stations.