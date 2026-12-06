# Server evidence numbers check (2026-12-06)

Checked: `current_system_critique.md section 4` in `docs/research/2026-12-06-gemini/`. A read-only check agent wrote this report; the coordinator saved it unchanged apart from typographic marks. The summary and what follows from it are in `../verification_review.md`.

I recomputed every numbered item from the server data, read-only. Most of the station-truth and RMA numbers match exactly. One claimed number is wrong (the Hamilton +8.05 °C error), one county-season count is off by one, and the chill-hour figures match only approximately, because the notes do not say how they were computed. My scratch folders on the Mac and the server are deleted.

## (1) Counts by verdict
I checked 29 claims: **18 CONFIRMED, 8 PARTLY, 2 WRONG, 1 UNSUPPORTED, 0 NOT CHECKED**.

The bias, frost-count and RMA figures reproduce to the stated decimals. The chill-hour figures reproduce only within about 1 to 15 h. The 6,353-night freeze spread is real, but a handful of bad station readings inflate it.

How each source was read:
- **Station-truth:** the 3 Dec run's parquet files under `data/evidence/derived/station-truth/`. There is no `raw/station-truth` data; that folder is empty.
- **Station chill and Tmax:** QC-passed hourly temperatures from `ghcnh-stations/hourly_<id>.parquet`.
- **Grid Tmax:** the daily archive `data/normalized/global/met_daily`, read at the nearest cell.
- **Grid chill:** the per-winter `chill_hours` in `reports/ui_snapshots.json` (12 Oct, profile `stage_thermal_v3`). Station-truth has no chill columns.
- **County outlines for item 10:** downloaded from the public Plotly `geojson-counties-fips.json`, which is not part of the repository.

## (2) Claims

| claim (short) | where in the notes | verdict | evidence (computed; filter) |
|---|---|---|---|
| 336 `pin_summary` rows | §4 Live server, line 78 | CONFIRMED | 336 rows = 84 pairs × 2 `grid_at` (pin, station) × 2 `basis` (local_night, utc_day). Grouping keys are `station_id, pin_id, grid_at, basis` (`KEYS` in `station_truth.py`). |
| 84 pairs, 58 pins, 63 stations | l.78 | CONFIRMED | 84 / 58 / 63. Only 50 pairs and 36 pins are benchmark pins; the other 34 pairs are lab sites (24) and evaluation sites (10). Several stations serve more than one pin, so there are only 69 distinct station × pin-cell combinations. |
| 1,418,062 paired days | l.78 | CONFIRMED | `len(daily_pairs)` = 1,418,062, matching the manifest. This counts all four grid_at × basis variants, so each station-day appears up to 4× per pin. There are 355,338 rows for pin/local_night alone. |
| Tmin bias mean +0.489, p05 −1.089, p95 +2.839 | l.79 | CONFIRMED | Unweighted mean and quantiles of the 84 per-pair `bias_mean_c` values with `grid_at=='pin' & basis=='local_night'`. Pooling the 355,338 days instead gives mean +0.469, p05 −2.97, p95 +4.14. Removing duplicate station × cell combinations (69) gives +0.458. |
| max +3.740 Okeechobee, min −4.374 Famailla | l.79 | CONFIRMED | Same rows: EVAL_Okeechobee / Okeechobee County AP +3.740; ar-famailla-tucuman / Teniente Benjamín Matienzo (37 km away, 456 m elevation) −4.374. |
| Freeze nights n 6,353, SD 4.879, p95 +4.924 | l.79 | PARTLY | Reproduced exactly with pin/local_night days where `station_tmin_c <= -2.2`: mean +0.752. But the SD is driven by bad station readings that passed QC: 70 nights have abs(bias) > 10 °C, the largest +64.66 (station −38.0 °C at Tampa on 8 Aug 2023; −39.0 °C at Live Oak on 25 Dec 2016). Dropping abs(bias) > 10 gives n 6,283, SD 2.530, p95 4.610. Removing station-day duplicates gives n 5,963, SD 4.065. |
| Hamilton 0/51 | l.79 | CONFIRMED | nz-waikato-ohaupo / NZM00093173, pin cell: hits_0 = 0, misses_0 = 51 (both bases). At ≤ −2.2 °C it is 0/8. Station years 2022 to 2026 only (1,438 nights). |
| +8.05 °C error on 7 Oct 2022 | l.79 | WRONG | local_night: station −2.8, grid 5.150 to **+7.95**. utc_day: station 1.2, grid 6.46 to +5.26. No combination gives 8.05. |
| Devonport 0/25 | l.79 | CONFIRMED | au-tas-penguin / ASN00091126: 0 hits, 25 misses at ≤ 0 °C. None at ≤ −2.2 °C. |
| Brooksville/Frogmore 1/47 freezes | l.79 | CONFIRMED | UF_Frogmore / USW00012818, ≤ −2.2 °C: 1 hit, 46 misses. At ≤ 0 °C: 10/116. UF_Frogmore is a lab site, not a benchmark pin. |
| Coihueco 31 Oct 2022, −2.0 °C, missed by +6.56 | l.79 | UNSUPPORTED | `daily_pairs` has no Chilean station row on 2022-10-31. The Chillán pair (CIN00360011) covers 2016 to 2018 only. |
| Waikato `grid_at=='station'` cuts bias +2.543 to +0.503 | l.79 | CONFIRMED | local_night per-pair means: pin cell +2.543, station cell +0.503 (utc_day +2.557 / +0.516). Frost hits at ≤ 0 °C rise from 0/51 to 7/51 with 1 false alarm. |
| "one tile inland" | l.79 | PARTLY | `grid_at` is the grid cell the comparison uses: 'pin' is the cell containing the pin (the one the app uses), 'station' the cell containing the station (`summary.json` definitions). The pin (175.3067 E) and the station (175.3333 E, 8.5 km apart) sit on either side of the 175.3125 E cell edge. The pin cell is centred at (−38.0, 175.0), the station cell at (−38.0, 175.625), so the station cell is the next cell east, away from the west coast. It is the station's own cell, not a deliberate step, and is based on 4 winters. |
| Penguin chill −827.9 h (893 vs 65) | l.80 | PARTLY | Devonport, winters with ≥ 80 % hourly coverage (10): station 890.5, grid 65.3, difference −825.2. Station-truth years with coverage scaling (9): 894.8 vs 67.9, −826.9. Devonport is in the same grid cell as the Penguin pin. |
| Waikato chill −588.6 | l.80 | CONFIRMED | Station-truth years, coverage-scaled: 867.2 vs 278.5 to −588.7. Unscaled: −572.0. Only 4 winters (2022 to 2025). |
| Coffs Harbour −192.6 | l.80 | CONFIRMED | Coverage-scaled −192.6; raw −192.3 (15 winters). The grid cell has 0 chill hours in all 15 winters. |
| Papanduva vs Major Vieira −139.9 (348 vs 208) | l.80 | PARTLY | 13 winters: station 343.8 raw / 347.9 scaled; grid 207.4; difference −136.4 / −140.5. The "Deciduous vs Semi-evergreen" labels compare classes from different series. |
| Famailla chill +608.4 | l.80 | PARTLY | +611.4 (scaled) to +623.2 under every variant tried; station about 256 to 267 h, grid 878.3 h. |
| Huelva +343 to +417 (stations 307 to 375, grid 718 to 724) | l.80 | PARTLY | Huelva station +348.5 to +367.2 (station 362 to 375); El Arenosillo +429.8 to +440.6 (station 298 to 321); Cartaya **+219.4 / +221.7** (station 627 to 640), outside the stated range. Grid on matching winters is 723 to 750 (846 to 862 for Cartaya's years); 718 never appears. |
| Famailla Tmax −3.45, ≥ 35 °C days 526 to 16 | l.80 | CONFIRMED | UTC-day station Tmax from days with ≥ 20 hours, station-truth years: bias −3.46, 527 vs 16 days (n 5,427). At the station's own cell: +3.02, 527 vs 1,152. |
| Huelva Tmax +3.00, 31 (El Arenosillo) vs 804 | l.80 | CONFIRMED | Same filter, SPM00008384: +3.00, 31 vs 804. The nearest station, Huelva (6.9 km), gives +0.73 and 370 vs 912. |
| RMA cause of loss: 3,241 rows, $573.03M, 51 FIPS | l.82 | CONFIRMED | 1995 to 2026 by `commodity_year` (2026 is a partial year, $42.07M; no blueberry rows before 1995). |
| 2011 to 2025: $516.56M, 2,526 rows, 50 FIPS | l.82 | CONFIRMED | Filter `commodity_year` 2011 to 2025. Filtering by `year_of_loss` instead gives $509.34M / 2,507 rows. |
| "Freeze $174.38M" | l.82 | PARTLY | This is `cause_family=='freeze'`, i.e. code 42 Freeze ($165.01M) plus code 41 Frost ($9.37M). The label hides that Frost is included. |
| Excess Moisture 79.69, Wind/Storm 76.15, Hail 68.74, Heat 30.28 | l.82 | CONFIRMED | Uses the adapter's `cause_family` groups. Wind/Storm = codes 46 Tropical Storm 23.31 + 47 Hurricane 17.70 + 61 Wind 22.26 + 92 Hurricane/TD 11.64 + 64 Tornado 1.23. Heat = code 12 (30.272) + code 62 Hot Wind (0.006). |
| RMA summary of business: 13,390 rows | l.82 | CONFIRMED | Commodity years 1999 to 2027; includes 509 rows for 2027. |
| 32 qualifying counties | l.82 | CONFIRMED | APH rows, 2011 to 2025, liability summed per county-year ≥ $1M in ≥ 8 years: 32 counties. |
| 434 county-seasons | l.82 | WRONG | The same rule gives **435** (all plans: 437; 2010 to 2024: 403; 2012 to 2026: 453 across 33 counties). 434 does not come out under any variant tried. |
| splits frost-protected vs unprotected acres | l.82 | PARTLY | Column `practice_code`/`practice_name`: 032 "Irr. With Frost Protection" vs 042 "Irr. Without Frost Protection", plus organic and container variants. These exist only in AL, FL, GA, NC and NJ (from 2004 on). The 12 qualifying counties in CA, MI, OR and WA have no such split. |

## Item 4: pairs with ≥ 10 station frost nights (≤ 0 °C)
Pin cell, local_night. "St" = station nights at or below the threshold; "hit" = grid also at or below it; "FA" = grid false alarms. Neither the pin registry nor the grid archive holds elevation, so I can give only the station elevation, not an elevation difference.

| pin | station | km | station elev (m) | St ≤ 0 | hit | FA | St ≤ −2.2 | hit | FA |
|---|---|---|---|---|---|---|---|---|---|
| EVAL_Arcadia | Punta Gorda | 35.9 | 6.1 | 21 | 13 | 0 | 1 | 1 | 0 |
| EVAL_Folkston | Jacksonville | 48.5 | 48.8 | 155 | 122 | 47 | 58 | 46 | 26 |
| EVAL_Homerville | Homerville AP | 2.8 | 57.3 | 281 | 179 | 26 | 65 | 52 | 53 |
| EVAL_Lake_Placid | Sebring 23 SSE | 16.1 | 45.7 | 44 | 21 | 3 | 20 | 8 | 0 |
| EVAL_Okeechobee | Okeechobee Co AP | 3.2 | 10.1 | 35 | 3 | 0 | 2 | 0 | 0 |
| EVAL_Valdosta | Valdosta Moody AFB | 16.7 | 71 | 210 | 178 | 54 | 67 | 64 | 60 |
| EVAL_Valdosta | Valdosta Rgnl | 6.3 | 58.8 | 251 | 189 | 58 | 92 | 77 | 54 |
| TARGET_PAPANDUVA | Major Vieira | 30.1 | 809.5 | 87 | 19 | 2 | 23 | 4 | 0 |
| UF_Astin_North_East | Zephyrhills | 23.8 | 27.4 | 38 | 8 | 0 | 9 | 3 | 0 |
| UF_Astin_North_East | Lakeland | 7.6 | 45.1 | 14 | 6 | 3 | 2 | 2 | 0 |
| UF_Astin_North_East | Tampa Vandenberg | 21.6 | 6.7 | 65 | 22 | 3 | 32 | 7 | 4 |
| UF_Astin_North_East | Plant City | 4.2 | 46.9 | 26 | 22 | 6 | 5 | 3 | 9 |
| UF_Citra | Ocala | 28.5 | 26.5 | 114 | 56 | 3 | 31 | 16 | 4 |
| UF_Clear_Springs | Bartow | 15.0 | 38.1 | 37 | 21 | 5 | 4 | 2 | 9 |
| UF_Dole | Bartow | 24.8 | 38.1 | 37 | 20 | 3 | 4 | 3 | 7 |
| UF_Dole | Winter Haven | 19.2 | 43.6 | 13 | 13 | 12 | 5 | 4 | 4 |
| UF_Frogmore | Zephyrhills | 24.7 | 27.4 | 38 | 3 | 0 | 9 | 1 | 0 |
| UF_Frogmore | Brooksville | 15.2 | 19.8 | 116 | 10 | 1 | 47 | 1 | 0 |
| UF_Georgia | Baxley | 23.4 | 61.3 | 191 | 118 | 21 | 31 | 26 | 43 |
| UF_Georgia | Alma | 5.5 | 58.2 | 310 | 223 | 54 | 121 | 100 | 44 |
| UF_H_A | Leesburg | 19.7 | 20.7 | 22 | 21 | 21 | 4 | 4 | 12 |
| UF_PF_Berry | Sebring 23 SSE | 16.6 | 45.7 | 44 | 17 | 1 | 20 | 4 | 0 |
| UF_Waldo | Keystone | 9.7 | 60 | 155 | 64 | 4 | 24 | 17 | 4 |
| UF_Waldo | Gainesville | 18.2 | 40.5 | 166 | 93 | 16 | 65 | 42 | 5 |
| UF_Wild_Goose | Leesburg | 16.9 | 20.7 | 22 | 22 | 36 | 4 | 4 | 18 |
| UF_Wild_Goose | The Villages | 17.8 | 27.1 | 40 | 32 | 4 | 7 | 6 | 10 |
| ar-concordia-entre-rios | Comodoro Pierrestegui | 10.9 | 34.1 | 33 | 15 | 8 | 7 | 4 | 1 |
| ar-famailla-tucuman | T. B. Matienzo | 37.4 | 455.7 | 15 | 12 | 83 | 0 | 0 | 24 |
| au-tas-penguin | Devonport | 30.4 | 8 | 25 | 0 | 0 | 0 | 0 | 0 |
| br-lages-sc | Lages | 1.8 | 952.7 | 31 | 23 | 9 | 7 | 7 | 11 |
| br-vacaria-rs | Vacaria (BRM) | 5.0 | 987.5 | 47 | 31 | 6 | 16 | 12 | 4 |
| br-vacaria-rs | Vacaria (BRN) | 5.0 | 969.9 | 80 | 57 | 14 | 28 | 19 | 6 |
| cl-chillan-nuble | Gral. B. O'Higgins | 6.6 | n/a | 87 | 10 | 5 | 21 | 1 | 0 |
| cl-linares-maule | Copihue Retreat | 29.7 | 162 | 35 | 6 | 1 | 13 | 0 | 0 |
| de-ni-vechta | Diepholz | 16.0 | 38.7 | 831 | 688 | 258 | 397 | 343 | 178 |
| de-ni-vechta | Groenkneten | 23.3 | 44 | 705 | 643 | 299 | 349 | 320 | 200 |
| es-hu-moguer | Huelva | 6.9 | 20 | 12 | 11 | 23 | 0 | 0 | 5 |
| es-hu-moguer | Cartaya | 22.6 | 15 | 18 | 9 | 11 | 1 | 1 | 3 |
| nz-waikato-ohaupo | Hamilton AWS | 8.5 | 53 | 51 | 0 | 0 | 8 | 0 | 0 |
| pl-lublin | Lublin Airport | 8.1 | 203 | 909 | 818 | 331 | 390 | 359 | 360 |
| pl-lublin | Lublin Radawiec | 12.2 | 240 | 1455 | 1400 | 515 | 851 | 828 | 430 |
| pt-sever-do-vouga | Ovar | 31.0 | 17.1 | 60 | 32 | 32 | 3 | 2 | 14 |
| us-fl-arcadia | Punta Gorda | 35.7 | 6.1 | 21 | 13 | 0 | 1 | 1 | 0 |
| us-fl-citra | Ocala | 29.7 | 26.5 | 114 | 56 | 3 | 31 | 16 | 4 |
| us-fl-groveland | Leesburg | 29.6 | 20.7 | 22 | 21 | 21 | 4 | 4 | 12 |
| us-fl-live-oak | Suwannee Co | 4.0 | 31.7 | 157 | 90 | 18 | 34 | 20 | 22 |
| us-fl-plant-city | Zephyrhills | 23.7 | 27.4 | 38 | 8 | 0 | 9 | 3 | 0 |
| us-fl-plant-city | Lakeland | 6.5 | 45.1 | 14 | 6 | 3 | 2 | 2 | 0 |
| us-fl-plant-city | Tampa Vandenberg | 22.8 | 6.7 | 65 | 22 | 3 | 32 | 7 | 4 |
| us-fl-plant-city | Plant City | 5.4 | 46.9 | 26 | 22 | 6 | 5 | 3 | 9 |
| us-fl-tallahassee | Tallahassee | 6.5 | 53.9 | 297 | 194 | 54 | 125 | 86 | 35 |
| us-fl-waldo | Keystone | 13.1 | 60 | 155 | 64 | 4 | 24 | 17 | 4 |
| us-fl-waldo | Gainesville | 15.1 | 40.5 | 166 | 93 | 16 | 65 | 42 | 5 |
| us-ga-alma | Baxley | 20.4 | 61.3 | 191 | 118 | 21 | 31 | 26 | 43 |
| us-ga-alma | Alma | 4.2 | 58.2 | 310 | 223 | 54 | 121 | 100 | 44 |
| us-ga-homerville | Homerville AP | 2.9 | 57.3 | 281 | 179 | 26 | 65 | 52 | 53 |
| us-mi-grand-junction | South Haven | 17.2 | 193 | 590 | 554 | 94 | 388 | 331 | 39 |
| us-mi-grand-junction | South Haven Rgnl | 16.2 | 203 | 1726 | 1384 | 89 | 1099 | 840 | 108 |
| us-ms-poplarville | George R Carr | 31.9 | 36.6 | 223 | 188 | 55 | 60 | 59 | 65 |
| us-nc-burgaw | Wilmington | 31.9 | 7 | 465 | 429 | 135 | 204 | 189 | 126 |
| us-nc-elizabethtown | Elizabethtown | 4.0 | 40.5 | 456 | 408 | 83 | 203 | 180 | 96 |
| us-nj-hammonton | Atlantic City | 28.8 | 17.7 | 1258 | 1123 | 214 | 826 | 681 | 193 |
| us-sc-loris | Whiteville | 29.0 | 29.9 | 470 | 254 | 11 | 179 | 99 | 8 |

## Item 5: pairs whose pin cell and station cell differ (32 of 84)
Columns are local_night bias at each cell, then hits and false alarms at ≤ 0 °C for each cell.

| pin | station | km | pin cell to station cell | bias pin / stn | St ≤ 0 | hit pin / stn | FA pin / stn |
|---|---|---|---|---|---|---|---|
| EVAL_Folkston | Jacksonville | 48.5 | (31.0,−81.875) to (30.5,−81.875) | −0.099 / +0.283 | 155 | 122 / 119 | 47 / 26 |
| EVAL_Lake_Placid | Sebring 23 SSE | 16.1 | (27.5,−81.25) to (27.0,−81.25) | +1.479 / +1.916 | 44 | 21 / 17 | 3 / 1 |
| EVAL_Okeechobee | Okeechobee | 3.2 | (27.0,−80.625) to (27.5,−80.625) | +3.740 / +2.804 | 35 | 3 / 6 | 0 / 0 |
| EVAL_Wauchula | Lake Wales | 42.9 | (27.5,−81.875) to (28.0,−81.875) | +1.200 / +0.777 | 4 | 2 / 3 | 0 / 0 |
| TARGET_PAPANDUVA | Major Vieira | 30.1 | (−26.5,−50.0) to (−26.5,−50.625) | +0.834 / −0.026 | 87 | 19 / 34 | 2 / 4 |
| UF_Astin_East | Tampa Knight | 29.1 | (27.5,−82.5) to (28.0,−82.5) | +0.436 / −0.307 | 5 | 1 / 2 | 0 / 0 |
| UF_Astin_North_East | Tampa Vandenberg | 21.6 | (28.0,−81.875) to (28.0,−82.5) | +0.924 / +2.241 | 65 | 22 / 3 | 3 / 0 |
| UF_Citra | Ocala | 28.5 | (29.5,−81.875) to (29.0,−82.5) | +0.794 / +1.710 | 114 | 56 / 25 | 3 / 1 |
| UF_Dole | Lake Wales | 18.9 | (28.0,−81.25) to (28.0,−81.875) | +1.273 / +0.777 | 4 | 2 / 3 | 0 / 0 |
| UF_Dole | Bartow | 24.8 | same | +1.119 / +0.635 | 37 | 20 / 21 | 3 / 5 |
| UF_Dole | Winter Haven | 19.2 | same | −0.422 / −0.905 | 13 | 13 / 12 | 12 / 16 |
| UF_Frogmore | Zephyrhills | 24.7 | (28.5,−82.5) to (28.0,−81.875) | +2.519 / +1.777 | 38 | 3 / 8 | 0 / 0 |
| UF_H_A | Leesburg | 19.7 | (28.5,−81.875) to (29.0,−81.875) | −0.525 / −0.934 | 22 | 21 / 22 | 21 / 36 |
| UF_River_Valley | Venice | 34.0 | (27.5,−81.875) to (27.0,−82.5) | −1.153 / +2.188 | 2 | 2 / 0 | 7 / 0 |
| UF_Waldo | Gainesville | 18.2 | (30.0,−81.875) to (29.5,−82.5) | +0.865 / +0.811 | 166 | 93 / 88 | 16 / 9 |
| ar-famailla-tucuman | T. B. Matienzo | 37.4 | (−27.0,−65.625) to (−27.0,−65.0) | −4.374 / +0.668 | 15 | 12 / 5 | 83 / 8 |
| au-tas-penguin | Burnie | 15.3 | (−41.0,146.25) to (−41.0,145.625) | +0.844 / −1.017 | 0 | 0 / 0 | 0 / 0 |
| br-pelotas-rs | Capão do Leão | 23.1 | (−31.5,−52.5) to (−32.0,−52.5) | −1.252 / −0.087 | 0 | 0 / 0 | 4 / 0 |
| co-guasca-cundinamarca | Guaymaral | 21.6 | (5.0,−73.75) to (5.0,−74.375) | +0.231 / +6.223 | 0 | 0 / 0 | 0 / 0 |
| de-ni-vechta | Groenkneten | 23.3 | (52.5,8.125) to (53.0,8.125) | −0.813 / −0.902 | 705 | 643 / 641 | 299 / 290 |
| es-hu-moguer | El Arenosillo | 21.4 | (37.5,−6.875) to (37.0,−6.875) | −1.076 / +2.747 | 7 | 4 / 0 | 30 / 0 |
| es-hu-moguer | Cartaya | 22.6 | same | +0.002 / +3.972 | 18 | 9 / 0 | 11 / 0 |
| nz-waikato-ohaupo | Hamilton AWS | 8.5 | (−38.0,175.0) to (−38.0,175.625) | +2.543 / +0.503 | 51 | 0 / 7 | 0 / 1 |
| pe-olmos | Motupe | 12.4 | (−6.0,−80.0) to (−6.0,−79.375) | +1.480 / −2.052 | 0 | 0 / 0 | 0 / 0 |
| pt-sever-do-vouga | Ovar | 31.0 | (40.5,−8.125) to (41.0,−8.75) | −1.495 / +1.655 | 60 | 32 / 0 | 32 / 0 |
| us-fl-citra | Ocala | 29.7 | (29.5,−81.875) to (29.0,−82.5) | +0.794 / +1.710 | 114 | 56 / 25 | 3 / 1 |
| us-fl-groveland | Leesburg | 29.6 | (28.5,−81.875) to (29.0,−81.875) | −0.525 / −0.934 | 22 | 21 / 22 | 21 / 36 |
| us-fl-plant-city | Tampa Vandenberg | 22.8 | (28.0,−81.875) to (28.0,−82.5) | +0.924 / +2.241 | 65 | 22 / 3 | 3 / 0 |
| us-fl-waldo | Gainesville | 15.1 | (30.0,−81.875) to (29.5,−82.5) | +0.865 / +0.811 | 166 | 93 / 88 | 16 / 9 |
| us-ms-poplarville | George R Carr | 31.9 | (31.0,−89.375) to (31.0,−90.0) | −0.728 / −0.758 | 223 | 188 / 186 | 55 / 51 |
| us-nj-hammonton | Atlantic City | 28.8 | (39.5,−75.0) to (39.5,−74.375) | −0.420 / +1.395 | 1258 | 1123 / 729 | 214 / 30 |
| us-sc-loris | Whiteville | 29.0 | (34.0,−78.75) to (34.5,−78.75) | +1.365 / −0.413 | 470 | 254 / 427 | 11 / 118 |

Moving to the station's cell does not consistently improve the bias. It drops at Waikato, Famailla, Okeechobee and Papanduva, and rises at Venice, Ovar, El Arenosillo, Cartaya, Guaymaral, Tampa Vandenberg and Atlantic City.

## Item 6: chill hours, all 84 pairs
**Definition** (the app's rule): hours below 7.2 °C over a six-month window, 1 Apr-1 Oct in the south and 1 Nov-1 May in the north, in UTC. Winters 2011 to 2025.
- **Station:** QC-passed readings averaged per UTC clock hour. Coverage is the share of window hours that have a reading.
- **Grid:** the pin's per-winter values from the snapshots, averaged over the same winters.
- **A** uses winters with ≥ 80 % coverage, raw counts.
- **B** uses the winters in station-truth's `years_used`, with station counts divided by coverage.

The notes' figures sit closest to B, but no single variant reproduces all of them exactly. UF_Frogmore and UF_Wild_Goose have no snapshot, so their grid values are blank (-).

| pin | station | winters with data / ≥ 80 % | station h (A) | grid h (A) | grid − station A | grid − station B (n) |
|---|---|---|---|---|---|---|
| EVAL_Arcadia | Punta Gorda | 15/15 | 81.0 | 86.5 | +5.5 | +5.1 (15) |
| EVAL_Folkston | Jacksonville | 15/15 | 485.5 | 577.3 | +91.9 | +91.7 (15) |
| EVAL_Homerville | Homerville AP | 15/13 | 767.9 | 714.0 | −53.9 | −53.1 (14) |
| EVAL_Lake_Placid | Sebring Rgnl | 9/7 | 89.6 | 97.0 | +7.4 | +2.4 (8) |
| EVAL_Lake_Placid | Sebring 23 SSE | 14/13 | 156.0 | 123.3 | −32.7 | −33.8 (13) |
| EVAL_Okeechobee | Okeechobee | 15/13 | 156.3 | 34.2 | −122.1 | −128.7 (14) |
| EVAL_Sebring | Sebring Rgnl | 9/7 | 89.6 | 97.0 | +7.4 | +2.4 (8) |
| EVAL_Valdosta | Moody AFB | 15/14 | 634.4 | 744.4 | +110.0 | +107.6 (15) |
| EVAL_Valdosta | Valdosta Rgnl | 15/15 | 621.0 | 748.7 | +127.7 | +126.6 (15) |
| EVAL_Wauchula | Lake Wales | 7/6 | 120.3 | 95.0 | −25.3 | −31.0 (5) |
| TARGET_PAPANDUVA | Major Vieira | 14/13 | 343.8 | 207.4 | −136.4 | −140.5 (13) |
| UF_Astin_East | Tampa Knight | 14/12 | 75.3 | 38.8 | −36.5 | −32.4 (8) |
| UF_Astin_North_East | Zephyrhills | 13/12 | 309.9 | 166.9 | −143.0 | −141.0 (11) |
| UF_Astin_North_East | Lakeland | 15/14 | 171.1 | 155.6 | −15.6 | −26.0 (14) |
| UF_Astin_North_East | Tampa Vandenberg | 15/15 | 232.5 | 173.0 | −59.5 | −69.1 (13) |
| UF_Astin_North_East | Plant City | 15/13 | 136.8 | 168.5 | +31.8 | +38.5 (14) |
| UF_Barben | Sebring Rgnl | 9/7 | 89.6 | 97.0 | +7.4 | +2.4 (8) |
| UF_Citra | Ocala | 15/15 | 369.5 | 349.5 | −20.0 | −32.2 (15) |
| UF_Clear_Springs | Lake Wales | 7/6 | 120.3 | 128.8 | +8.5 | +2.0 (5) |
| UF_Clear_Springs | Bartow | 15/13 | 154.6 | 179.2 | +24.6 | +11.3 (14) |
| UF_Dole | Lake Wales | 7/6 | 120.3 | 100.8 | −19.5 | −26.0 (5) |
| UF_Dole | Winter Haven | 15/15 | 81.9 | 141.7 | +59.8 | +59.0 (15) |
| UF_Dole | Bartow | 15/13 | 154.6 | 146.2 | −8.4 | −19.7 (14) |
| UF_Frogmore | Zephyrhills | 13/12 | 309.9 | n/a | n/a | n/a |
| UF_Frogmore | Brooksville | 15/15 | 310.1 | n/a | n/a | n/a |
| UF_Georgia | Baxley | 12/10 | 794.8 | 750.8 | −44.0 | −60.6 (11) |
| UF_Georgia | Alma | 15/15 | 725.1 | 800.9 | +75.9 | +72.8 (15) |
| UF_H_A | Leesburg | 15/15 | 152.9 | 209.7 | +56.8 | +56.6 (15) |
| UF_PF_Berry | Sebring 23 SSE | 14/13 | 156.0 | 92.7 | −63.3 | −64.4 (13) |
| UF_River_Valley | Venice | 15/13 | 46.2 | 115.8 | +69.5 | +88.0 (12) |
| UF_Waldo | Keystone | 15/14 | 459.8 | 395.8 | −64.0 | −75.6 (14) |
| UF_Waldo | Gainesville | 15/15 | 429.9 | 420.3 | −9.5 | −10.5 (15) |
| UF_Wild_Goose | Leesburg | 15/15 | 152.9 | n/a | n/a | n/a |
| UF_Wild_Goose | The Villages | 8/7 | 282.0 | n/a | n/a | n/a |
| ar-concordia-entre-rios | Pierrestegui | 15/7 | 396.7 | 553.9 | +157.1 | +148.2 (7) |
| ar-famailla-tucuman | T. B. Matienzo | 15/15 | 256.1 | 878.3 | +622.2 | +611.4 (15) |
| au-nsw-coffs-harbour | Coffs Harbour | 15/15 | 192.3 | 0.0 | −192.3 | −192.6 (15) |
| au-tas-penguin | Devonport | 14/10 | 890.5 | 65.3 | −825.2 | −826.9 (9) |
| au-tas-penguin | Burnie | 12/11 | 300.0 | 62.3 | −237.7 | −235.0 (10) |
| br-lages-sc | Lages | 11/7 | 382.6 | 504.0 | +121.4 | +112.9 (7) |
| br-pelotas-rs | Capão do Leão | 3/1 | 318.0 | 466.0 | +148.0 | +148.0 (1) |
| br-piracicaba-sp | Piracicaba (BRM) | 9/7 | 16.1 | 15.6 | −0.6 | −0.3 (4) |
| br-piracicaba-sp | Piracicaba (BRN) | 10/7 | 18.9 | 13.9 | −5.0 | −6.2 (8) |
| br-vacaria-rs | Vacaria (BRM) | 10/7 | 532.6 | 578.3 | +45.7 | −27.1 (7) |
| br-vacaria-rs | Vacaria (BRN) | 11/10 | 574.8 | 624.9 | +50.1 | +25.8 (10) |
| cl-chillan-nuble | Gral. B. O'Higgins | 9/4 | 1333.5 | 1281.0 | −52.5 | −191.5 (3) |
| cl-linares-maule | Copihue Retreat | 3/2 | 1381.5 | 1180.0 | −201.5 | −401.2 (1) |
| co-guasca-cundinamarca | Guaymaral | 11/1 | 49.0 | 11.0 | −38.0 | −47.1 (1) |
| de-ni-vechta | Diepholz | 15/14 | 2832.8 | 3075.4 | +242.6 | +238.7 (14) |
| de-ni-vechta | Groenkneten | 15/15 | 2838.5 | 3075.9 | +237.3 | +213.3 (14) |
| es-hu-moguer | Huelva | 15/15 | 362.1 | 723.3 | +361.2 | +348.5 (15) |
| es-hu-moguer | El Arenosillo | 15/14 | 298.4 | 734.5 | +436.1 | +429.8 (13) |
| es-hu-moguer | Cartaya | 7/7 | 626.9 | 846.3 | +219.4 | +221.7 (6) |
| ma-agadir-souss | Al Massira | 15/15 | 156.4 | 47.5 | −108.9 | −113.8 (15) |
| nz-waikato-ohaupo | Hamilton AWS | 5/4 | 850.5 | 278.5 | −572.0 | −588.7 (4) |
| pe-olmos | Motupe | 6/3 | 0.0 | 0.0 | 0.0 | 0.0 (2) |
| pl-lublin | Lublin Airport | 12/10 | 3327.0 | 3597.2 | +270.2 | +218.8 (10) |
| pl-lublin | Lublin Radawiec | 15/15 | 3486.3 | 3604.2 | +117.9 | +114.9 (15) |
| pt-sever-do-vouga | Ovar | 14/6 | 786.0 | 1465.8 | +679.8 | +619.7 (6) |
| us-fl-arcadia | Punta Gorda | 15/15 | 81.0 | 86.5 | +5.5 | +5.1 (15) |
| us-fl-citra | Ocala | 15/15 | 369.5 | 349.5 | −20.0 | −32.2 (15) |
| us-fl-groveland | Leesburg | 15/15 | 152.9 | 209.7 | +56.8 | +56.6 (15) |
| us-fl-homestead | Homestead AFB | 15/15 | 10.6 | 0.9 | −9.7 | −9.8 (15) |
| us-fl-homestead | Miami Kendall | 15/15 | 13.7 | 0.9 | −12.7 | −14.0 (14) |
| us-fl-live-oak | Suwannee Co | 12/10 | 560.4 | 621.5 | +61.1 | +107.3 (12) |
| us-fl-plant-city | Zephyrhills | 13/12 | 309.9 | 166.9 | −143.0 | −141.0 (11) |
| us-fl-plant-city | Lakeland | 15/14 | 171.1 | 155.6 | −15.6 | −26.0 (14) |
| us-fl-plant-city | Tampa Vandenberg | 15/15 | 232.5 | 173.0 | −59.5 | −69.1 (13) |
| us-fl-plant-city | Plant City | 15/13 | 136.8 | 168.5 | +31.8 | +38.5 (14) |
| us-fl-sebring | Sebring Rgnl | 9/7 | 89.6 | 97.0 | +7.4 | +2.4 (8) |
| us-fl-tallahassee | Tallahassee | 15/15 | 587.0 | 717.3 | +130.3 | +129.8 (15) |
| us-fl-waldo | Keystone | 15/14 | 459.8 | 395.8 | −64.0 | −75.6 (14) |
| us-fl-waldo | Gainesville | 15/15 | 429.9 | 420.3 | −9.5 | −10.5 (15) |
| us-ga-alma | Baxley | 12/10 | 794.8 | 750.8 | −44.0 | −60.6 (11) |
| us-ga-alma | Alma | 15/15 | 725.1 | 800.9 | +75.9 | +72.8 (15) |
| us-ga-homerville | Homerville AP | 15/13 | 767.9 | 714.0 | −53.9 | −53.1 (14) |
| us-mi-grand-junction | South Haven | 15/8 | 3177.9 | 3623.8 | +445.9 | +206.1 (8) |
| us-mi-grand-junction | South Haven Rgnl | 15/15 | 3400.5 | 3628.5 | +228.0 | +211.0 (15) |
| us-ms-poplarville | George R Carr | 13/12 | 814.7 | 951.1 | +136.4 | +138.4 (12) |
| us-nc-burgaw | Wilmington | 15/15 | 1073.4 | 1400.6 | +327.2 | +326.5 (15) |
| us-nc-elizabethtown | Elizabethtown | 15/14 | 1274.8 | 1431.1 | +156.4 | +122.8 (12) |
| us-nj-hammonton | Atlantic City | 15/15 | 2373.1 | 2730.8 | +357.7 | +344.9 (15) |
| us-sc-loris | Whiteville | 15/15 | 1196.4 | 1042.7 | −153.7 | −181.0 (14) |
| za-wc-george | George | 15/14 | 197.1 | 16.3 | −180.9 | −187.8 (14) |

## Item 8: freeze indemnity, 2011 to 2025
Freeze here is the `cause_family` group (codes 42 Freeze + 41 Frost), $174.38M in total.

- **By state ($M):** GA 107.19, NC 23.41, CA 20.64, FL 7.54, MI 6.63, WA 3.84, NJ 3.35, OR 1.78, ME 0.00.
- **By month of loss ($M):** Jan 16.91, Feb 36.42, Mar 96.95, Apr 16.90, May 2.35, Jun 1.09, Jul 0.00, Aug 0.05, Sep 0.01, Oct 0.27, Nov 0.04, Dec 3.40.
- **Code 42 Freeze alone, by state:** GA 104.59, NC 22.31, CA 19.00. March in Georgia alone is $76.22M.

## Items 9 to 10: the 32 qualifying counties
Seasons are the number of years with ≥ $1M APH liability. Distance is the shortest distance from the county outline to the nearest of the 53 benchmark pins; 0 means the county contains a pin.

| state | counties (seasons; distance to nearest benchmark pin, km) |
|---|---|
| CA | Fresno 15; Kern 15; Tulare 15; Ventura 10. Nearest pin is 1,270 km or more away. |
| FL | Alachua 15 (contains us-fl-waldo); Hillsborough 11 (contains us-fl-plant-city); Lake 10 (contains us-fl-groveland); Polk 15 (5.6); Putnam 9 (8.5) |
| GA | Appling 15 (12.3); Atkinson 13 (16.4); Bacon 15 (contains us-ga-alma); Berrien 9 (30.3); Brantley 11 (38.9); Clinch 15 (contains us-ga-homerville); Coffee 11 (13.7); Pierce 15 (14.3); Ware 15 (8.5) |
| MI | Allegan 15 (2.0); Ottawa 15 (40.7); Van Buren 15 (contains us-mi-grand-junction) |
| NC | Bladen 15 (contains us-nc-elizabethtown); Duplin 13 (18.8); Pender 15 (contains us-nc-burgaw); Sampson 15 (22.7) |
| NJ | Atlantic 15 (contains us-nj-hammonton); Burlington 13 (11.4) |
| OR | Marion 15; Washington 15. Nearest pin is 2,300 km or more away. |
| WA | Benton 13; Skagit 12; Whatcom 15. Nearest pin is 2,300 km or more away. |

**Item 10:** 9 counties contain a benchmark pin, and 23 contain one or lie within 50 km of one. The 9 counties in CA, OR and WA have no benchmark pin within 1,000 km.

## (3) Most consequential problems
1. **The freeze-night spread is mostly bad station data.** The SD of 4.879 °C and the large errors behind it come mainly from readings that passed GHCNh QC but are impossible, such as −38 °C at Tampa in August and −39 °C at Live Oak at Christmas. Without the 70 nights with abs(bias) > 10 °C, the SD is 2.53 °C. Station-days shared by several pins are also counted more than once.
2. **The chill-hour figures cannot be traced to a method.** Station-truth computes no chill, and the notes give no definition, winters or coverage rule. Under the app's rule, Penguin, Papanduva, Famailla and Huelva reproduce only within 1 to 15 h. The Waikato figure rests on 4 winters. The Huelva range leaves out Cartaya (+219 h).
3. **Two specific numbers do not reproduce.** The Hamilton 7 Oct 2022 error is +7.95 °C, not +8.05. The county-season count is 435, not 434.
4. **The Coihueco 31 Oct 2022 frost is not in station-truth.** There is no 2022 Chilean station row in `daily_pairs`.
5. **The Waikato "one tile inland" improvement is a cell-edge effect.** The pin is about 0.5 km from the cell edge and the station sits just across it, 8.5 km from the pin. Across all 32 pairs where the two cells differ, moving to the station's cell makes the bias worse about as often as better.
6. **Two labels need qualifying.**
   - **Huelva Tmax:** "+3.00 °C" comes from El Arenosillo, 21 km away in another grid cell. The nearest station, 6.9 km away, gives +0.73 °C.
   - **RMA "Freeze" $174.38M:** this includes $9.37M coded as Frost.
7. **The frost-protected versus unprotected split covers only part of the 32 counties.** It exists in AL, FL, GA, NC and NJ, so the 12 qualifying counties in CA, MI, OR and WA cannot be split.