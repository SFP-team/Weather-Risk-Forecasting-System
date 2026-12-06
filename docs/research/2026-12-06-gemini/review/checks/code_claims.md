# Code claims check (2026-12-06)

Checked: `current_system_critique.md sections 1, 3 and 5` in `docs/research/2026-12-06-gemini/`. A read-only check agent wrote this report; the coordinator saved it unchanged apart from typographic marks. The summary and what follows from it are in `../verification_review.md`.

I checked 43 separate claims. **31 CONFIRMED, 7 PARTLY, 1 WRONG, 0 UNSUPPORTED, 4 NOT CHECKED.** Main-line code came from the working tree and the branch code from `git show evergreen-analyses:…`.

I made 15 calls to the live API, the full allowance, and it was up. The calls covered Chao, Ovalle, Ica, Homestead, George, Penguin, Arcadia, Olmos, Zapotlán, Piracicaba, Larache, Coffs Harbour, Marondera, Waldo town and the registered Waldo pin. For every site I recomputed `select_favourable()` from the API's own measures and tolerances, and the result matched the API's favourable list each time.

Many confirmed claims are true in the code but cannot change a result at a real site, or change it only slightly. These are marked "no real-site effect" or "small effect" in the table.

### Item 1: the numbers

The Botrytis index is computed at W = 32 h with no temperature bound. The anthracnose index is computed at W = 51 h; it is zero outside 7 to 35 °C and uses a temperature floor of 10 °C.

| T (°C) | −45 | −40 | −30 | −20 | −10 | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Botrytis | 1.000 | 0.966 | 0.000 | 0.000 | 0.000 | 0.0008 | 0.073 | 0.818 | 0.988 | 0.997 | 0.990 | 0.683 | 0.002 | 0.000 |
| Anthracnose | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.214 | 0.847 | 0.999 | 1.000 | 1.000 | 0.266 | 0 |

**Where the indices cross the thresholds:**
- **Botrytis ≥ 0.5:** T ≤ −38.7 °C and 8.1 to 30.6 °C.
- **Botrytis ≥ 0.7:** T ≤ −39.1 °C and 9.2 to 29.9 °C.
- **Anthracnose ≥ 0.15:** 7.0 to 35.0 °C.
- **Anthracnose ≥ 0.5:** 13.0 to 34.6 °C.
- **Anthracnose ≥ 0.7:** 14.1 to 34.3 °C.

**Where the results are physically absurd:**
- **Botrytis:** only the cold branch is absurd. For the index to reach 0.5, the mean temperature of the whole wet period must be at or below −38.7 °C at W = 32 h, −40.3 °C at W = 16 h, or −43.2 °C at W = 8 h. Between about −35 and 0 °C the index stays near zero.
- **Anthracnose:** it has no absurd range. It sits flat at 0.214 (moderate) from 7 to 10 °C because of the 10 °C floor.

**Where the indices are used:**
- Botrytis is used only inside the flowering window.
- Anthracnose is used from flowering start to harvest end.
- Nothing limits the calendar months. Scan cycles start in all 12 months.

### Main table

| claim (short) | where in the notes | verdict | evidence |
|---|---|---|---|
| Botrytis polynomial has no temperature bound | §3.1, `production.py:400` | CONFIRMED, no real-site effect | `fb = -4.268 - 0.0901*wb + 0.0294*wb*temp - 2.35e-5*wb*temp**3`, with no clip on `temp`. Only anthracnose has `np.where((temp >= low) & (temp <= high)…)`. The lowest daily Tmin in any flowering window across the 15 API results is −4.9 °C (Waldo). |
| RH ≥ 90 % counts as wet below 0 °C | §3.1, `:391` | CONFIRMED | `wet = np.flatnonzero(valid & (rh >= p['wet_rh_pct']))`. RH uses the Magnus formula over water, with no temperature condition. Sub-zero wet hours add to W and lower the mean T; they do not raise the index. |
| The cubic crosses zero near −38.7 °C; index 0.966 at −40 °C and 1.000 at −45 °C | §3.1 | CONFIRMED | Computed root −38.69 °C; index 0.9659 at −40 °C and 1.0000 at −45 °C (f = 19.04). |
| Up to 3 missing hours are bridged into one wet spell | §3.2, `:391-394` | CONFIRMED, no effect on the archive path | Missing hours are not wet. `np.diff(wet) > 4` merges wet hours with ≤ 3 hours between them, whether those hours are dry or missing. W counts wet hours only. The archive path refuses any gap: `if len(frame) != 140256 or not np.isfinite(...).all(): raise` (`hourly_archive.py:50-51`). Pilot parquet files read through `hourly_for` are not checked for completeness, and I did not check them. |
| A spell crossing midnight is assigned to the later day; an incomplete earlier day becomes NaN while the later day keeps the value | §3.2, `:405-408` | CONFIRMED (mechanism) | `index=day[last]` puts the spell on the local day of its last wet hour. `out[(counts < 24)] = np.nan` blanks only the incomplete day. Calling the later day's duration "corrupted" is too strong: W is undercounted only if the missing hours would have been wet. |
| A zero-length fruit stage leads to `incomplete_metrics` | §3.3, `:460, 735, 750-752` | CONFIRMED in code, unreachable with v3 constants | `if values is None or last < first: return None`, then `row['issues'][key] = …` and the status becomes `incomplete_metrics`. With the 30 °C cap (at most 23 GDD a day), the gap from flowering end to harvest start is at least 14 days by brute force, so the fruit window is at least 13 days. Extreme heat therefore cannot cause this. `profile()` checks only `req[0] < req[1]` and `req[2] < req[3]`, so a future profile could. |
| 30 °C cap applies to stages and bud freeze but not to forcing or `production_gdd` | §3.4, `:506, 572, 590, 714` | CONFIRMED, small effect | `:506` passes `upper`. `:590` uses `np.minimum(tmean, p['stage_gdd_upper_c'])`. `:714` calls `reach(..., p['gdd_to_budbreak'], p['gdd_base_c'])` without `upper`. `:572` uses `np.maximum(heat - base, 0)`. `production_gdd` is used nowhere except the metric catalog. I did not measure how often Tmean > 30 °C between the chill date and budbreak. |
| The chill-date day counts in forcing | §3.4, `:714` | CONFIRMED, small effect | `reach(days, chill_date, …)` includes the whole day of `chill_date`, while `stage_dates` starts at `origin + d(days=1)`. Budbreak can move by at most one day. |
| Daily data on UTC days are joined to local-day infection and bee-flight values | §3.5, `:388, 420, 442-456` | CONFIRMED, documented | `round(lon / 15)` shifts the hours, and `Days` reindexes everything onto one daily calendar. The daily data are UTC (`postprocess.py:184`). Offset: −8 h at lon −120 and +12 h at lon +175 (175/15 = 11.67). LIMITATIONS says this "affects window edges only". |
| Banker's rounding differs from `station_truth.py` | §3.5 | CONFIRMED, contrived | `station_truth.py:37-39` rounds halves away from zero. The two rules differ only when lon/15 is exactly an even integer + 0.5, i.e. lon exactly ±7.5, ±37.5, ±67.5, ±97.5, ±127.5 or ±157.5. `station_truth` does not feed `production.py`. |
| 23.44° tropical cliff; Mengzi at 23.36° N, 490 h, Deciduous 11/15, 8 km inside | §3.6, `:1214` | CONFIRMED | `tropical = abs(lat) < 23.44` uses the pin latitude. `benchmark.json` for Mengzi: lat 23.364, 490.4 h, Deciduous 11 and Semi-evergreen 4, `managed_cycle`. The distance is 0.076°, about 8.4 km. |
| A 'Transitional' site outside the tropics runs the winter clock | §3.6 | CONFIRMED in code, no benchmark instance | `chill_clock` excludes only `'Evergreen'` and `None`. Nine Evergreen winters out of 15 is below the 2/3 majority, so the class becomes `'Transitional'`. George is Transitional (9 E, 6 SE) but has 0/15 calendars, so it is scanned. Waikato is Transitional (7 SE, 8 D) and runs the clock. |
| Each crop-loss family is tested separately against 50 % | §3.7, `:1156` | PARTLY | Mechanism holds: `crop_loss = [name for name in loss_names if name in recurring]`, with `recurring` tested per family. **The note's example is wrong:** freeze families count complete cycles only. With 3 stalls there are 12 complete cycles, so 6 bud-freeze years give 6/12 = 0.50, which meets `>= min_frequency` and excludes the start. A real case: in the Waldo-town comparison scan, the 1 Jan start is favourable with bud freeze 2/15, flowering freeze 6/15 and fruit frost 3/15. |
| Events count high-risk days; measures use moderate risk | §3.8, `:1100, 1133, 1145` | CONFIRMED | Events use `key = 'crop_high_infection_days'` (anthracnose ≥ 0.50 or Botrytis ≥ 0.70). Measures use `disease_keys = INFECTION_METRICS[1:]` (anthracnose ≥ 0.15 or Botrytis ≥ 0.50). |
| Chao 1 Jan to 1 Jun: not favourable, recurring list empty | §3.8 | CONFIRMED | All 11 starts are rankable, `recurring = []`, and disease event frequency is 0. The front is the single start 08-01. Every excluded start fails tolerance on `disease_weather` alone (tolerance 0.0105). Its disease share is 0.019 to 0.244, against 0.0007 for 08-01. |
| Chao "0 % frost/heat/rain" | §3.8 | PARTLY | Frost and heat are 0. Heavy-rain event frequency is 0.07 to 0.13 for 8 of the 11 starts (15 Jan to 1 May). |
| Ovalle 24/24 | §3.9 | PARTLY | 24/24 is right, but at the benchmark pin the scan role is `comparison`: the chill clock applies. Ovalle is not scan-primary there. |
| Ica 24/24 | §3.9 | CONFIRMED | 24/24, scan-primary. |
| Homestead 19/24 | §3.9 | CONFIRMED | 19/24, scan-primary. |
| George 17/24 | §3.9 | CONFIRMED | 17/24, scan-primary. |
| Penguin 17/18 | §3.9 | CONFIRMED | 17 favourable out of 18 eligible starts (24 in total). Six starts (1 May to 15 Jul) are excluded as recurring cycle failure. |
| Arcadia's 15 Sep start is favourable with disease weather in 100 % of cycles | §3.9 | CONFIRMED | Favourable and on the front. Disease_weather events 15/15. |
| "13 to 24 of 24 favourable at 8 of 30 scan-primary sites" | §3.9 | NOT CHECKED | The 30/71-site set is not available to me. `benchmark.json` has 17 scan-primary sites out of 53. Of the 12 I queried, 5 reach ≥ 13: Ica 24, Homestead 19, George 17, Penguin 17, Larache 13. The other 7 have 4 to 8. Not queried: Los Reyes, El Fuerte, Guasca, Agadir, Mengzi. |
| Pareto keeps 40 %-freeze starts | §3.9, `:1077-1086` | CONFIRMED | In the Waldo-town comparison scan, the 1 Jan start (flowering freeze 6/15) is on the front because its disease share, 0.160, is the lowest. The scan has 8 measures, and the crop-loss tolerance is `1/cycles`. |
| Exact 1e-7 coordinate match | §5.1, `location_api.py:216, 224-225` | CONFIRMED | `abs(s['lat']-lat)<1e-7 and abs(s['lon']-lon)<1e-7` is used for both the site and the soil records. |
| Waldo town shows no soil | §5.1 | CONFIRMED, but the cause is not quite the one stated | Waldo town (29.7897, −82.1671): `soil = []`. The benchmark-registered Waldo pin (29.7897, −82.1676) also returns `soil = []`. Soil is fetched only for the pilot sites in `config/sites.json` (`soil_pilot.py:66`). The Waldo pilot pin is 29.795286, −82.129853 (`thermal_reference.json`), 3.6 km from the town point. I had no API calls left to test the pilot pin. |
| Waldo town loses the published planting season | §5.1 | CONFIRMED | Town: `published = None`. Registered pin: "Mid-December to mid-February". The season is looked up through `site['region']`, which exists only after an exact match. |
| `isComplete` turns `incomplete_metrics` winters into grey bars | §5.3, `season-views.js:75` | PARTLY | `w.status === 'complete' && …`. In the season ribbon these winters go to the hatched 'none' layer (`:105`). In "Every winter" they are drawn as stage spans at 55 % opacity with a status label (`:456-458`). No benchmark site-winter has `incomplete_metrics` (590 complete, 201 chill_not_met, 4 incomplete_stage_dates). |
| One-character words are dropped | §5.3, `place_index.py:169` | CONFIRMED | `filters = [t for t in terms if len(t) > 1]; if not filters: return []`. This runs before the exact `norm = ?` lookup at `:174`. `fold()` does not transliterate CJK. |
| Pre-2015 Moroccan polygons | §5.3, `evidence.js:215-229` | PARTLY | The cited lines are generic id and name matching. The dependence is in the data: `dist/geography/places-v1.json.gz` (Natural Earth admin-1 5.1.1) has 16 Moroccan regions (Suss-Massa-Draa, Tangier-Tetouan, Gharb-Chrarda-Béni Hssen, …). `ibo-regional-v1.json` maps MA-SMD and MA-NORTH to ids 1695, 505 and 2212. Morocco has had 12 regions since decree 2-15-40 of 20 Feb 2015 ([collectivites-territoriales.gov.ma](https://www.collectivites-territoriales.gov.ma/sites/default/files/inline-files/D%C3%A9coupage%20r%C3%A9gional%20FR.pdf)). |
| `registerTool` hook is present | §5.3, `app.js:799-807` | CONFIRMED | `if(document.modelContext?.registerTool){ … name:'analyze_blueberry_location' …`. The hook occupies lines 799 to 806; line 807 is the closing brace. |
| The hook is "unapproved" | §5.3 | NOT CHECKED | This is about an approval record, not about the code. |
| `county_fips` is set only for `cz_type == 'C'` | §5.4, `storm_events.py:96` | CONFIRMED, deliberate | `county = frame.cz_type.eq('C')`. The comment says "zone numbers are not FIPS counties". NWSI 10-1605 (26 Jul 2021) §2.1.1, p. 4, designates Frost/Freeze, Heat and Excessive Heat as Z (zone) events, so all of them have a null `county_fips`. |
| This explains why the March 2022 GA/NC freezes looked missing | §5.4 | NOT CHECKED | Needs server data, which this task did not cover. |
| `hazard_calendar()` uses the daily rule (rain ≥ 0.1 mm) | §5.5, branch `production.py:1240` | PARTLY | It does: `(tmean >= 15…) & (rh >= 85) & (rain >= 0.1)`. But it is a new weekly panel, and its label says "(the daily disease proxy)". The branch's scan and risk ranking still use the hourly model, so "silently reverts" is too strong. |
| `yearround.js` drops stalled years from the denominator | §5.5, `:58-62` | CONFIRMED | `done = years.filter(y => y.outcome === 'complete' …); share = hits / done.length`. |
| Line 162 tests only `harvest_start` | §5.5, `yearround.js:162` | PARTLY (wrong line) | Line 162 is the El Niño legend. The test is at `:58-59`: `wanted.has(monthOf(s.budbreak, y.offset_days.harvest_start))`. The comment at `:53-54` says this ("first pick"). |
| `startSvg()` clips cycles longer than 365 days | §5.5 | CONFIRMED | `span = 365` (`:82`), and the stage rectangles use `Math.min(b + 1, span)` (`:106`). |
| 42 Node UI tests | §1 | CONFIRMED (static count) | 30 `test(` call sites; two loops expand them (6 + 6 + 3 cases). Per file: evidence-validator 10, preview-ui 20, season-views 6, shared 6, total 42. I did not run the tests. |
| 269 `def test_` methods in the repository | §1 | CONFIRMED | 269 in `.py` files on `main` (271 on `evergreen-analyses`). |
| 241 of them under `tests/` | §1 | WRONG | All 269 are under `tests/`: evidence 83, ops 7, weather 179. |
| 262 Python tests executed on the server | §1 | NOT CHECKED | No server access in this task. |
| `thermal_reference()` at lines 1261 to 1287 gives 85, 633 and 1,242 from offsets +14, +70 and +110 days | §1 | CONFIRMED | The function starts at `:1261` and its return ends at `:1287`. The spans are `(0, 14)`, `(14, 70)` and `(14, 110)`, so +70 and +110 count from flowering start, not from budbreak. `docs/weather/production/thermal_reference.json` gives medians 84.89, 632.95 and 1242.44, with n = 15 at Waldo. |

### Most consequential WRONG, PARTLY and NOT CHECKED items
- **Crop-loss example (§3.7):** the gap it describes is real, but the 6/6/3 example would be excluded, because bud freeze reaches 6/12 = 50 % of complete cycles. A real case is in the Waldo comparison scan: the 1 Jan start is favourable with 2 bud-freeze, 6 bloom-freeze and 3 fruit-frost years out of 15.
- **Scan-primary counts (§3.9):** Ovalle's scan is a comparison, not primary, at the benchmark pin. "8 of 30 sites" could not be checked. In the benchmark set, 5 of the 12 scan-primary sites I queried reach at least 13 favourable starts.
- **Soil lookup at Waldo (§5.1):** soil is missing even at the registered benchmark Waldo pin. Soil exists only at pilot pins; the Waldo pilot pin is 3.6 km from the town point. So the issue is exact matching against pilot pins, not a near miss of a few hundred metres.
- **Test count (§1):** "241 under `tests/`" is wrong; all 269 are there.
- **`evergreen-analyses` branch (§5.5):** the disease rule in `hazard_calendar()` is labelled as the daily proxy and only feeds the new weekly panel, so "silently reverts" overstates it. The `harvest_start` check is at lines 58 to 59, not 162.
- **`isComplete` (§5.3):** the grey-bar description is only partly right, and the case never occurs in the 53-site benchmark.
- **Code-true, no real-site effect:** the Botrytis cold blow-up, the zero-length fruit stage, the rounding difference, and missing-hour bridging on the archive path (which refuses gaps) are all true in code but cannot change a real-site result. The chill-date day and the UTC/local join change dates by a day or less at window edges.