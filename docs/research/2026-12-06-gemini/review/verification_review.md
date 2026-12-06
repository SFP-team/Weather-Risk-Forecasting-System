# Verification of the Gemini research notes

Date: 2026-12-06. Reviewer: Claude (coordinator) with four read-only check agents. Subject: the six notes in `docs/research/2026-12-06-gemini/` (branch `gemini/research`, commit `99a1388`). Scope: the science and its accuracy. Latency, hosting, ports and cost were not reviewed.

## 1. Verdict

- **The notes read this project accurately.** Of 202 claims checked against their sources, 133 hold, 52 hold in part, 9 are wrong, 4 have no support and 4 could not be checked. All of the roughly 75 benchmark statistics I recomputed from `benchmark.json` matched.
- **The diagnosis is right on its main points.** One plant model for every site, a weather grid that misleads at coasts and mountains, a risk list that hides one-in-four freezes, and an evergreen scan that cannot choose between start dates.
- **The proposed rebuild (`stage_biophysical_v4`, 75 builder-days) should not be approved as written.** Two of its pass marks are circular or have no baseline, it adds many constants that nobody has tested, and one design choice cites a paper that does not say what the notes claim.
- **A smaller route gets to a more correct analysis sooner:** collect observed dates, score today's model against them, then change one thing at a time. This review ran the first three such tests on data the project already holds. They point at one setting above all others: the 50-hour chill switch.

## 2. What was checked

| Check | Claims | Hold | Partly | Wrong | No support | Not checked | Full report |
|---|---|---|---|---|---|---|---|
| IBO page citations, against the report text on the server | 104 | 73 | 23 | 5 | 3 | 0 | `checks/ibo_citations.md` |
| Literature claims, against the papers | 26 | 11 | 14 | 1 | 0 | 0 | `checks/literature.md` |
| Numbers the notes say they measured on the server | 29 | 18 | 8 | 2 | 1 | 0 | `checks/server_evidence.md` |
| Claims about our code | 43 | 31 | 7 | 1 | 0 | 4 | `checks/code_claims.md` |
| **Total** | **202** | **133** | **52** | **9** | **4** | **4** | |

- The literature check also resolved all 92 DOIs in the notes: 89 lead to the cited paper, 2 lead to a different paper and 1 does not resolve.
- I recomputed the notes' benchmark table (species, hemisphere and cover), the risk-list counts, the planting scores, the chill-hour and chill-portion pairs and the December budbreak dates. All matched. One sentence mixes two figures: 83.3% is 30 of 36 sites of all species, while 26 of 30 southern highbush sites is 86.7% (`current_system_critique.md`, section 4).
- Not reviewed: the market survey in `similar_tools.md` beyond its 6 DOIs and 3 claims, the 75-day effort estimate, and anything about speed or hosting.

## 3. What the notes get right, and why it matters

**1. One plant model for every site is the largest error.** The app runs a single southern highbush clock, calibrated at Waldo, everywhere. The benchmark shows where that fails:

| Group | Bloom midpoint in published months | Harvest midpoint in published months |
|---|---|---|
| Southern highbush, 46 sites | 14 of 20 | 26 of 30 |
| Northern highbush only, 5 sites | 1 of 4 | 4 of 4 |
| Rabbiteye only, 2 sites | 1 of 2 | 0 of 2 |
| Northern hemisphere | 11 of 18 | 21 of 22 |
| Southern hemisphere | 5 of 8 | 9 of 14 |

The model also breaks bud in December at high-chill sites (Burgaw 29 December, Loris 27 December, Tallahassee 22 December, Poplarville 14 December). That puts a bloom freeze in 11 of 15 winters at Burgaw and 14 of 15 at Poplarville.

**2. The 50-hour chill switch is below the lab's own published data.** Olmstead and others (2015, J. Amer. Pomol. Soc. 69:4-10) forced shoots of 25 UF genotypes after 50, 100, 150 and 200 chill hours. In the season the authors treat as representative, 0, 3, 10 and 18 genotypes reached 70% floral budbreak. The authors state that no genotype had a 50-hour requirement. Section 6.1 tests this against observed dates.

**3. The weather grid misleads at coasts and mountains.** One grid cell is about 55 km wide. Where it mixes sea and land, or valley and mountain, winter nights come out wrong. Mean chill hours, grid against the nearest station:

| Site (station, distance) | Station | Grid | Winters |
|---|---|---|---|
| Penguin, Tasmania (Devonport, 30 km) | 890 | 65 | 10 |
| Waikato, New Zealand (Hamilton, 9 km) | 850 | 279 | 4 |
| George, South Africa | 197 | 16 | 14 |
| Coffs Harbour, Australia | 192 | 0 | 15 |
| Agadir, Morocco | 156 | 48 | 15 |
| Famaillá, Argentina (airport, 37 km) | 256 | 878 | 15 |
| Moguer, Spain (Huelva, 7 km) | 362 | 723 | 15 |
| Waldo, Florida (Gainesville, 15 km) | 430 | 420 | 15 |
| Citra, Florida (Ocala, 30 km) | 370 | 350 | 15 |

The grid errs in both directions: too warm on coasts, too cold where the cell takes in mountains. Florida is close. A station is not the farm, so part of each gap is distance and elevation.

The grid also misses frost nights (station at or below 0 °C, 32 °F). It caught 0 of 51 at Hamilton, 0 of 25 at Devonport, 10 of 87 at Chillán, 93 of 166 at Gainesville for Waldo, 56 of 114 at Ocala for Citra and 223 of 310 at Alma.

**4. The risk list hides real risks and repeats one.** A risk is listed only when it occurs in at least half the winters. Harvest heavy rain is listed at 28 of 36 calendar sites and ranks first at 26, so it tells sites apart poorly. Eight sites list nothing. Waldo's bloom freeze, 4 winters in 15, is not in the headline list.

**5. The evergreen scan cannot choose.** The scan keeps every start date that is best on any one of 8 measures. It keeps 24 of 24 starts at Ica, 19 of 24 at Homestead, 17 of 24 at George and 17 of 18 at Penguin. At Arcadia it calls the 15 September start favourable although disease weather occurs in 15 of 15 cycles. At Chao, starts are dropped for differences in mild disease days while the page lists no recurring risk, so the user cannot see why.

**6. Chill portions separate production systems better than chill hours.** Tested in section 6.2: chill portions win in every version of the test, by 3 sites of 46 when the cut-offs are fitted on other regions.

**7. Useful facts for later work.**
- The IBO reports of 2023 to 2026 grant reuse, including derivative and commercial use, with attribution (2026 edition, p. 285).
- USDA-ARS Poplarville published bloom and ripening dates for 187 southern highbush genotypes (doi 10.15482/USDA.ADC/28339583.v1, U.S. public domain).
- USA-NPN highbush observations are CC BY 4.0. AgERA5 daily weather at 0.1° is CC BY 4.0.

## 4. Corrections needed before anyone relies on the notes

| Where | The notes say | The source says |
|---|---|---|
| Brief section 2, proposal | Fernandez 2022 shows a 12-parameter PhenoFlex model overfits below 25 site-years, so fix the Dynamic Model constants; error 3.6 to 4.2 days | The DOI given is a Belgian pear frost paper. The real paper (10.1016/j.agrformet.2022.109020) fitted all 12 parameters on 59 seasons, with error 2.3 days, or 5.5 with marginal warm winters. It gives no 25 site-year rule and no advice to fix constants |
| Brief section 7 | Gama 2021: the advisory system cut sprays by 41 to 68% | Sprays, model against grower standard, at four farms: 3 and 3, 4 and 7, 3 and 3, 6 and 5 |
| Brief section 7 | Miles 2013: anthracnose infection is strictly gated by rain or irrigation splash | Not in the abstract, which also reports models driven by relative humidity (full text not read). The proposal's split of the two disease models rests on this |
| Brief section 3 | Spann 2004: 8.6 against 38.0 flower buds; heat diverted carbon into shoots | The counts are the note-writer's averages over two treatment lengths. The paper found no significant effect of temperature on cane length or dry weight |
| Brief sections 1 and 6 | Ogden and van Iersel 2009: tunnels 0 to 1.5 °C colder; light cut by 25% | The paper says minimums fell 1 to 5 °C (1.8 to 9 °F) below outside air on many nights. No 25% figure |
| Brief section 7 | Yang 2019: berries 5 to 11 °C above air; damage at 41 to 43 °C | 7 to 11 °C (12.6 to 19.8 °F) above air. Tested berry temperatures were 42, 44, 46 and 48 °C |
| Brief section 7 | Leaf rust optimum 21.5 to 22 °C on blueberry | Measured on rhododendron (Pfister 2004) |
| Brief section 2 | Olmstead 2015 shows leaf buds need more chill than flower buds | The paper measured flower buds only. Its page range is 4-10, not 130 |
| Brief section 2 | Norvell and Moore 1982 tested 1, 6 and 12 °C on 'Bluecrop' and 'Coville' and rejected Utah units | Only 'Bluecrop' was tested at fixed temperatures, on leaf budbreak. The authors propose a modified Utah model |
| Brief section 1 | Arcadia is USPP26780 | That is an Impatiens patent. Arcadia is PP26,313 |
| Brief | Two DOIs and four citations | The Bañados and Strik 2006 DOI leads to another paper; the Darnell 1991 DOI does not resolve. Shine and Buchanan 1982, Maticorena and Escobedo 2024, "Orga 2021" and Gómez Martínez 2010 left no trace |
| Brief sections 3 and 4 | Sekoya Pop held flower set through the 2023 El Niño (Córdova 2026 thesis) | The thesis does not mention El Niño |
| Similar tools | Hochman 2009 shows farmers decide better with natural frequencies | The paper says nothing on this |
| Proposal | Wallach 2025 supports choosing between model structures by AICc | It uses AICc to choose which parameters to calibrate |
| Proposal | "7,257 MERRA-2 cells" | 7,257 is the number of download tiles |
| Proposal, system classes | The seasonal evergreen class is under 10 chill portions, with Huelva, Agadir and the Western Cape as examples | On our data those sites have 72, 15 and 33 to 92 chill portions |
| IBO section 1 | The 2024 split-page text file drops lines on five pages, including a retail table | The file has every number and word on those pages. The planned re-extraction is not needed |
| IBO section 4 | Peru: Lambayeque 24%, Ica 13% | 26% and 10% (2026, p. 78) |
| IBO section 4 | Chile: red-light varieties down to 2.7% | 2.7% is the growth in export volume (2026, p. 84) |
| IBO section 5 | South African airfreight jumped to 39% | It fell from 45% in 2023 to 39% in 2024 |
| IBO sections 3 to 5 | Border prices of 5.82 and 7.01 dollars per kg, Berries ZA 42.79 kt, Legacy 30 against Duke 10 t/ha and five more items | Not on the cited pages |
| IBO section 6 | 49.4% of our regional records are stale | 77 of 156 records cite no 2025 or 2026 edition, but 38 of those are dated events, which do not go stale. At most 39 records (25%) could be |
| Critique section 4 | Hamilton error of +8.05 °C on 7 October 2022; 434 county-seasons | +7.95 °C (14.3 °F); 435 |
| Critique section 4 | A Coihueco frost on 31 October 2022 missed by 6.56 °C, from the station table | The station table has no Chilean row for that date |
| Critique section 4 | On freeze nights the grid error has a spread of 4.9 °C | 70 impossible station readings inflate it, for example -38 °C at Tampa in August. Without them the spread is 2.5 °C (4.5 °F). This is a fault in our own station table |
| Critique section 4, proposal | Stepping Waikato one cell inland cuts the bias from +2.5 to +0.5 °C, so route coastal pins inland | True at Waikato, where the station sits just across a cell edge. Across all 32 station pairs where the pin's cell and the station's cell differ, the station's own cell matches the station better in 13 and worse in 19 |
| Critique section 1 | 241 of 269 tests are under `tests/` | All 269 are |

On this sample, treat the IBO synthesis as reliable for licences, headline tables and large revisions, and check any single figure against its page before reuse.

## 5. Reported defects that cannot change a real result

The critique lists nine code defects. The mechanism is real in all nine, though one example is wrong. Four of the reported points cannot affect any real site and need no priority:

| Reported defect | Why it does not matter |
|---|---|
| The Botrytis formula has no temperature limit and returns high risk in extreme cold | Only when the mean of a wet period is at or below -38.7 °C (-37.7 °F). The coldest bloom night at the sites checked was -4.9 °C (23.2 °F) |
| A zero-length fruit stage marks the winter incomplete | Cannot occur with the current heat sums: the gap is at least 13 days |
| Two rounding rules for the time-zone shift | They differ only at a few exact longitudes, such as 7.5° or 37.5° |
| Missing hours can be bridged inside a wet spell | The archive refuses any series with a gap |

Two more move a date by a day or less (the day chill is met counts toward heat; daily data on UTC days joined to local days). The three that do change results are all in the scan: separate 50% tests per loss type, listed events built from high-risk days while selection uses moderate-risk days, and the 8-measure selection in point 5 above. A fourth, the tropical cut at 23.44° latitude, changes one benchmark site (Mengzi, 8 km inside the line).

## 6. New evidence from this review

`verification_checks.py` produced every number in this section, and `verification_checks.json` holds its output.

### 6.1 Observed dates at Poplarville: the chill switch is the problem

The benchmark pin for Poplarville sits on the USDA-ARS station that recorded the dates. This is the first comparison of the model with observed dates, not published months.

| | 2021 | 2022 |
|---|---|---|
| Observed flowering day, median of 166 and 182 genotypes | 7 March | 2 March |
| Model flowering window today (50 hours) | 25 January to 20 March | 25 December to 27 February |
| Model midpoint minus observed median | 14 days early | 35 days early |
| Genotype flowering days inside the model window | 140 of 166 | 62 of 182 |
| Observed ripening day, median | 10 May | 11 May |
| Model harvest window today | 24 April to 4 June | 12 April to 21 May |
| Model midpoint minus observed median | 4 days late | 9 days early |
| Genotype ripening days inside the model window | 159 of 160 | 163 of 176 |

Harvest is good. Bloom is 2 to 5 weeks early. The clearest signal is how much bloom moved between the two years, because it does not depend on how the flowering day was recorded. In the grid record for this site, December 2020 was the coldest of 15 Decembers (8.8 °C, 47.9 °F) and December 2021 the warmest (15.3 °C, 59.5 °F). Across 165 genotypes recorded in both years, flowering still came only a median of 3 days earlier in 2022.

| Chill requirement | Model bloom shift, 2022 against 2021 | Flowering days inside the window, both years | Ripening days inside the window | Start of flowering minus Florida cultivars' median |
|---|---|---|---|---|
| 50 hours (today) | 26 days earlier | 202 of 348 | 322 of 336 | 31 and 55 days early |
| 100 hours | 40 days earlier | 263 of 348 | 332 of 336 | 0 and 51 days early |
| 150 hours | 28.5 days earlier | 291 of 348 | 335 of 336 | 0 and 40 days early |
| 200 hours | 2.5 days earlier | 271 of 348 | 336 of 336 | 1 and 3 days late |
| 300 hours | 8 days later | 153 of 348 | 300 of 336 | 4 and 19 days late |
| Observed | 3 days earlier | | | |

- Only a requirement near 200 hours reproduces what the plants did. Below it, a warm early winter pulls the modelled bloom forward by weeks.
- The 13 Florida cultivars in the table (Emerald, Jewel, Farthing, Arcadia, Star, Windsor and seven more) did not behave like 50-hour plants either. Their median flowering day was 25 February 2021 and 18 February 2022.
- At 200 hours the model's bloom-to-harvest interval is 68.5 and 66 days, against an observed median of 66 and 69. At 50 hours it is 82.5 and 95.5. So the heat sums are sound. Today's good harvest dates come from two errors cancelling: bloom too early, then a fruit period too long.

The same change at other sites, as winters out of 15 whose modelled bloom midpoint falls in the published bloom months:

| Site | 50 hours | 150 hours | 200 hours | Bloom-freeze winters at 50 and 200 hours |
|---|---|---|---|---|
| Waldo | 10 | 15 | 14 | 4 and 1 |
| Citra | 10 | 14 | 14 of 14 | 3 and 1 |
| Alma, Georgia | 11 | 15 | 15 | 11 and 8 |
| Burgaw, North Carolina | 8 | 13 | 14 | 11 and 9 |
| Poplarville | 1 | 6 | 9 | 14 and 7 |
| Plant City | 12 | 4 of 10 | 2 of 3 | 1 and 0 |

Plant City shows the cost. Only 3 of 15 winters reach 200 hours there, so a single higher number would take the winter calendar away from central Florida. One number cannot serve both regions.

Limits: one site, two years, weather from the grid cell (which runs about 136 chill hours above the nearest station), and the table does not define "flowering day". This is evidence for a decision, not a calibration.

### 6.2 Chill hours or chill portions for the production system

Each rule classifies a winter as evergreen, semi-evergreen or deciduous and takes the class held in at least 10 of 15 winters. Scores are sites of 46 that match the published system.

| Rule | Correct of 46 |
|---|---|
| Today's chill-hour cut-offs (100 and 300 hours) | 35 |
| The notes' chill-portion cut-offs (10 and 25), applied per winter as the notes specify | 36 |
| The same cut-offs applied to the 15-year mean | 40 |
| Best chill-hour cut-offs, fitted on all 46 sites | 36 |
| Best chill-portion cut-offs, fitted on all 46 sites | 38 |
| Chill hours, fitted without one region and tested on it | 32 |
| Chill portions, same test | 35 |
| Chill hours, fitted without one country and tested on it | 33 |
| Chill portions, same test | 36 |

- Chill portions beat chill hours in every version of the test: by 2 sites when both are fitted on all 46, and by 3 when a region or a country is left out. The direction of the notes' claim is right.
- The promised 40 of 46 appears only when the cut-offs are applied to the mean, on the sites they were chosen with. As a blind pass mark it is circular.
- Of the 10 sites the per-winter rule still misses, 5 sit near a cut-off and have no two-thirds majority (Sebring, Citra, Guasca, Larache, Agadir). The other 5 come out deciduous. At four of them growers run evergreen or mixed systems despite ample chill (Moguer, Odemira, Wolseley, Mengzi), and no chill measure fixes that: the published label mixes what the climate allows with what growers decide. At Famaillá the grid is far colder than the station (section 3).
- Part of the chill-portion gain at George, Waikato and the Moroccan sites may be the grid's coastal warm bias in another form, because chill portions still count the milder hours a warm-biased cell reports. Settle the weather first, then repeat this test.

### 6.3 Insured freeze losses: no baseline existed for the proposed pass mark

The notes set a pass mark of AUROC 0.75 or better for predicting freeze losses in 32 US counties, and record the current value as untested. AUROC is the chance that a loss year ranks above a quiet year: 0.5 is a coin toss and 1.0 is perfect.

I measured it for the 10 benchmark sites whose county has insurance data: 141 county-years, 27 of them loss years (freeze and frost payments of at least 5% of insured value).

| Predictor, ranked within each site | AUROC | 90% interval |
|---|---|---|
| Model: bloom-freeze days (what the app lists) | 0.57 | 0.46 to 0.69 |
| Model: freeze days at any stage | 0.45 | 0.34 to 0.56 |
| Grid, lowest night in the published bloom months and the month after | 0.59 | 0.47 to 0.70 |
| Station, lowest night in the same window (134 county-years) | 0.59 | 0.50 to 0.69 |
| Grid on those same nights | 0.57 | 0.47 to 0.68 |

- Today's model is close to a coin toss. It flagged a bloom freeze in 7 of the 13 county-years with payments of at least 10% of insured value, and in 18 of 69 with payments under 1%.
- Station thermometers do no better than the grid. At these ten sites the grid's coldest spring night matches the station on average (0.07 °C, 0.1 °F, colder). The grid is not what limits this test.
- The largest loss shows the cause. In 2017 Bacon County, Georgia, was paid 61% of insured value, and the insurance record dates all of it to March. The model had bloom starting on 12 January and saw no freeze in bloom. Timing of the crop stage is the missing piece, which leads back to section 6.1. [Inference: the stage explanation fits the cases but was not tested here.]
- County payments are a noisy target. They mix rabbiteye with highbush, and protected with unprotected fields. Georgia took 107 of the 174 million dollars paid for freeze in 2011 to 2025, and March alone 97 million.
- A pass mark of 0.75 has nothing under it yet. A fair first target is to beat 0.59 clearly, on years not used for tuning.

## 7. Assessment of the proposed v4 model

**Keep, because the evidence supports it:**
- Fix the weather before the biology.
- Replace the single plant with cultivar groups.
- Treat chill portions as the candidate chill measure for the production system.
- Show how often every hazard occurs, with no 50% cut.
- Anchor the evergreen planner on a pruning date and a target harvest.
- Write pass marks down before running a test.

**Change:**
- **Measure before building.** Only the benchmark figures have a baseline today. Sections 6.1 and 6.3 add two more. Every pass mark needs one.
- **Pass marks.** 40 of 46 is circular (section 6.2). AUROC 0.75 has no basis (section 6.3). Splitting odd and even years tests the same sites in neighbouring years, which is the easy case. Leaving a whole region out, which the plan also lists, should be the headline test. Month-level windows cannot show a two-week improvement, so date-level truth has to come first.
- **Untested constants.** The critique faults today's model for 51 uncalibrated settings. The proposal adds its own: chill-portion cut-offs of 10 and 25, eight cultivar groups with chill ranges, a tunnel heating formula, pot heating factors of 0.90 and 0.35, terrain weights of 0.6 and 0.4, and an induction rule. The proposal document tags three items as inference. The brief itself says no published chill-portion cut-offs exist for blueberry.
- **Downscaling.** The proposal fixes a four-part design in advance. Its first part rests on one site, and the wider station table does not support it. Its second part uses CHELSA monthly normals for 1981 to 2010, while our weather is 2011 to 2025, and monthly means do not correct the coldest nights. Choose the method by a station comparison (section 8, step 3).
- **Model form.** PhenoFlex and a hierarchical Bayesian fit need many site-years of observed dates. We hold two years at one site. The reason given for the reduced-parameter design is not in the cited paper. Two or three chill classes on the existing clock can be tested now.
- **Size.** 75 builder-days of new physics before the first truth table is the wrong order.

**Not yet:**
- **Tunnel and pot physics.** No validation data, and the tunnel papers support less than the notes take from them.
- **Splitting anthracnose from Botrytis by rain splash.** The claim behind it is not in the abstract of Miles 2013.
- **Calibrating risks on 32 US counties.** 9 of the 32 are in California, Oregon and Washington with no benchmark site within 1,000 km, and only 20 separate frost-protected from unprotected fields.
- **Re-extracting the IBO 2024 report.** The defect does not exist.

## 8. What I would do, in order

| Step | Why | Needs | Pass mark |
|---|---|---|---|
| 1. Build a table of observed bloom and harvest dates and a scoring script; score today's model first | Month-level benchmarks cannot tell a good change from a bad one. Section 6.1 shows what dates reveal | UF trial dates if the supervisor releases them for private use on the server; Poplarville (in hand); USA-NPN; published trial tables | A recorded baseline for today's model on every source |
| 2. Replace the single 50-hour switch with chill classes: a low-chill class for central Florida and evergreen types, and a standard class near 150 to 200 hours, chosen by the site's chill supply or by the user | Sections 3 and 6.1. It also removes the December budbreak and most of the false bloom freezes | A supervisor decision; step 1 for the test | Bloom shift between years within a week of observed on dates not used to choose the classes; central Florida keeps its calendar |
| 3. Clean the station table, then compare weather options at the 63 stations: today's cell, the nearest land cell, AgERA5 at 0.1°, a CHELSA-adjusted series, and station-based correction | Section 3, point 3. The remedy differs by region and the notes' remedy is untested | A free Copernicus account for a small AgERA5 pull at station cells; a screen for impossible station readings | Frost-night hit rate and chill error, by region, against today's cell |
| 4. Until step 3 lands, flag sites where the cell is known to misrepresent the pin (coast, mountain) | The station table already identifies them, and nothing uses it | Nothing new | A notice on the page |
| 5. Repeat the chill-portion test on corrected weather; adopt cut-offs fitted with regions left out | Section 6.2 | Step 3 | The out-of-sample gain persists |
| 6. Show every hazard as "x of 15 winters"; give the scan one clear ranking, and build listed risks and selection from the same measure | Section 3, points 4 and 5 | A decision on how to weigh hazards | No start with a hazard in every cycle is called favourable |
| 7. Rerun the freeze-loss test after steps 2 and 3 | Section 6.3 | Steps 2 and 3 | Clearly above 0.59 on held-out years |
| 8. Evergreen planner | Already planned; decide after the expert meeting | Expert input | To be set with the expert |
| 9. Small code fixes from section 5 | Cheap, no effect on results | Nothing | Tests pass |

Steps 1, 2, 4 and 6 use only data the project already holds.

## 9. Decisions for the user and supervisor

1. **UF trial dates.** May bloom and harvest dates from UF trials be used privately on the server? This is the most valuable single input. Nothing would go to GitHub.
2. **The 50-hour switch.** Is 50 hours meant as the requirement for all southern highbush, or for the low-chill evergreen types only? Sections 3 and 6.1 give the evidence for two classes.
3. **Weather comparison.** Approve a free Copernicus account and a small AgERA5 download for the station cells, or limit step 3 to data already held.
4. **The v4 plan.** I recommend approving none of it yet. Ask for the corrections in section 4 and for pass marks rebuilt on measured baselines.
5. **The public branch.** Section 2 of `current_system_critique.md` summarises and compares the supplied R workflows and the four HTML reports. `AGENTS.md` says those need a publication review first. The files themselves are not published. The same note carries four links with this Mac's local path. Decide whether Gemini should remove both in a follow-up commit.

## 10. Housekeeping

- Gemini changed no code. The deployed files still match `main` by hash, and all four services are running.
- It ran the test suite inside the deployed `code/` folder, which left bytecode caches there. The runbook asks for a staging copy.
- This review made no change to `main`, the app or the server. Its staging folder on the server is removed.

## 11. Reproducing the numbers

- **Script:** `verification_checks.py`, run on the server from a flat staging copy of `code/`. Its header gives the command. Output: `verification_checks.json`.
- **Inputs:** `reports/ui_snapshots.json` (model `stage_thermal_v3` at 50 hours, 12 October run), `benchmark_sites.json`, the two RMA tables, the station table `daily_pairs.parquet`, the daily weather archive and the hourly archive.
- **Poplarville table:** "Phenotypic data -Agdata.xlsx" from doi 10.15482/USDA.ADC/28339583.v1, SHA-256 `b9791eb2bd2f2893ae06abcb6e6bb40674183350a4ab1123e4dcb28b1273b9fa`. Not stored in Git.
- **Section 6.1:** flowering and ripening days are the table's values, in day of year, averaged over plants. The model's flowering window runs from 85 to 375 growing degree-days (base 7 °C, 44.6 °F) after budbreak. The chill requirement was the only setting changed.
- **Section 6.3:** a loss year has freeze plus frost indemnity of at least 5% of the county's insured liability for that crop year. Station nights more than 10 °C from the grid were dropped (95 of 79,813). Intervals come from 600 bootstrap draws of county-years.
- **Check reports:** `checks/` holds the four agents' reports as delivered.
