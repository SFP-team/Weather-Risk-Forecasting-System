# Proposed solution: `stage_biophysical_v4` and commercial-grade platform design

Prepared 2026-12-06 for the UF Blueberry Breeding Lab. Rather than tweaking hand-set constants inside `stage_thermal_v3`, this blueprint replaces the weather processing, biological core, management modifiers, validation contract, evidence service, and serving stack from first principles while keeping the project's proven assets (completed global NASA POWER archives, 5.17M-place GeoNames FTS5 index, strict missing-data hygiene, and licensed IBO 2023 to 2026 texts). Analytical projections and engineering estimates are marked `[Inference]`.

## 1. Architectural overview: four firewalled layers

```text
[ User Input: Pin/Search + Cultivar Archetype (1 of 8) + Setup (Open/Tunnel x Ground/Pots)
  + Optional Biofix Override + Optional Soil/Water Lab Override ]
                                      |
             +------------------------+------------------------+
             v                                                 v
LAYER 1: WEATHER & DOWNSCALING                      LAYER 4B: EVIDENCE & RAG v2
- Tier 0 (Phase 1A): f_land coastal routing         - Isolated process on free port 8810+
  + 1 km CHELSA v2.1 (CC0, ~3.8 GB)                   (verified via ss -tln; never 8788/8792)
  + 250-500 m int8 TPI (~2.0 GB) + /vsicurl/ GLO-90 - Read-only SQLite FTS5 + Admin-2 polygons
  + GHCNh cold-tail QDM + IANA local civil days     - 3-lane rights split (public / internal / blocked)
- Tier 1 (Phase 3): <=60 GB cropped 5 km CHIRPS v3  - CI AST import-lint FIREWALL (Layers 1-3
  / 9 km AgERA5 blueberry-belt daily precipitation    never import evidence, rag, or llm)
             |                                                 |
             v                                                 |
LAYER 3A: MANAGEMENT PHYSICS (management.py)                   |
- Pre-phenology transforms for tunnels, rain                   |
  shelters, & 35-40 L pots (returns open_field                 |
  baseline AND selected_setup side by side)                    |
             |                                                 |
             v                                                 |
LAYER 2: BIOPHYSICAL PHENOLOGY, EVERGREEN & RISKS              |
- 8 cultivar archetypes (NHB, 4 SHB, RE, boreal)               |
- Dynamic Model CP (fixed Arrhenius) + smooth                  |
  PhenoFlex / Cannell-Smith chill-forcing overlap              |
- AgMIP nested AICc ripening (cohort vs canopy)                |
- Pruning-anchored Seasonal vs Programmable FBI                |
- Offline Hierarchical Bayesian draws (<40 ms CI)              |
- Dual-Axis YLI risks + FAWN wet-bulb + Miles 2013             |
- Soil-thermal planting + Mahalanobis UF envelope              |
             |                                                 |
             v                                                 |
LAYER 3B: THREE-TIER SOIL STACK (in-ground only)               |
- Tier 1: Grower Soil & Water Lab Override + CaCO3             |
- Tier 2: US USDA NRCS SSURGO SDA (10-30 m, PD)                |
- Tier 3: Local 1 km SoilGrids 2.0 + ISRIC ECe                 |
  COGs (~2.0 GB, CC BY 4.0) + /vsicurl/ 250 m                  |
             |                                                 |
             +------------------------+------------------------+
                                      v
                LAYER 4A: TRUSTWORTHY UX & TWO-STAGE LAUNCH
                - Natural frequencies ("12 of 15 winters") + decile curves
                - Stage 1 UF Beta (cloudflared HTTPS) -> Stage 2 Public Launch
                  (Cloudflare R2 precomputed baseline <50 ms + R2 PMTiles
                   + FastAPI/Uvicorn/ARQ custom compute + 3-tier OIDC RBAC)
                - Part 3 private UF genotypes isolated in encrypted RBAC schema
```

## 2. Layer 1: Lightweight physical weather downscaling

Fitting crop parameters directly to raw 55 km MERRA-2 grids bakes coastal ocean bias (`-828 h` chill at Penguin, `0/51` frosts at Hamilton) and mountain contamination (`-4.37 C` Tmin at Famailla, `+417 h` chill at Huelva) straight into biology. Conversely, mirroring a 20 TB global ERA5-Land hourly cube onto `/media/fpt/fpt2` (`373.7 GiB` free) is unnecessary and infeasible. We downscale MERRA-2 in two clean tiers that stay well inside server disk headroom (`>295 GiB` kept free).

### Tier 0: Global temperature, terrain, and coastal downscaling (`~7.8 GB` static, `<15 ms`/query, Phase 1A)

1. **Coastal and lake land-fraction routing (`0 GB` extra):** Precompute 1 km land fraction $f_{\text{land}}(c) \in [0, 1]$ for all 7,257 MERRA-2 cells (`<1 MB`). When a land pin falls inside a water-mixed tile ($f_{\text{land}}(c_0) < 0.75$), blend neighboring tiles in its 3x3 window (`<= 75 km`) with $f_{\text{land}} \ge 0.75$ weighted by $w_c \propto f_{\text{land}}(c)^2 \exp(-d/35\text{ km})$. On our server's `station-truth` table at Waikato, stepping one tile inland already drops `Tmin` bias from `+2.543 C` to `+0.503 C`. True small islands ($\max f_{\text{land}} < 0.30$) retain $c_0$ with a `maritime_grid_cell` badge.
2. **1 km CHELSA v2.1 monthly diurnal deltas (`~3.8 GB` COGs, `CC0 1.0 Public Domain`):** Store 24 compressed monthly `tasmin` and `tasmax` Cloud-Optimized GeoTIFFs from CHELSA v2.1 (Karger et al., 2017; datasets verified `CC0 1.0` on `chelsa-climate.org`, unlike non-commercial `WorldClim v2.1`) plus MERRA-2 cell averages (`<25 MB`). Interpolating monthly deltas smoothly to day-of-year $d$:
   $$\Delta_{\text{clim},\min}(d) = T_{\min,d}^{\text{CHELSA,1km}}(\text{pin}) - \overline{T}_{\min,d}^{\text{MERRA2}}(c^*), \qquad \Delta_{\text{clim},\max}(d) = T_{\max,d}^{\text{CHELSA,1km}}(\text{pin}) - \overline{T}_{\max,d}^{\text{MERRA2}}(c^*)$$
   This single step splits 360 m Famailla from 2,000 m Tafi del Valle, restores highland elevation at Guasca (2,700 m), and removes Sierra Morena interior hill bias at Huelva without using naive constant 6.5 K/km lapse rates (which fail on calm valley inversions; Rolland, 2003).
3. **Radiative cold-air drainage (`~2.0 GB` quantized `int8` `TPI_500/2500` + on-demand `/vsicurl/` GLO-90):** Storing raw global 90 m Copernicus GLO-90 locally requires ~150 to 250 GB compressed (~600 GB raw), which exceeds our server disk budget. Instead, store global 60 S to 65 N quantized `int8` multi-scale Topographic Position Index (`TPI_500` and `TPI_2500` at 250 to 500 m, `~2.0 GB`) locally, and stream exact 90 m Copernicus GLO-90 windows on demand via `/vsicurl/` cached per pin. Because katabatic cold air pools only on calm clear nights, gate daily drainage $\Delta_{\text{CAP},d}$ by clearness index $K_{T,d} = R_{s,d}/R_{a,d}$ and 10 m wind $u_{10,d}$ (Lundquist et al., 2008):
   $$\Psi_{\text{rad},d} = \operatorname{clip}\!\left(\frac{K_{T,d} - 0.30}{0.45}, 0, 1\right)\exp\!\left(-\frac{u_{10,d}}{3.0}\right), \qquad \Delta_{\text{CAP},d} = \Psi_{\text{rad},d}\,\gamma_{\text{CAP}}\operatorname{clip}\!\left(\frac{0.6\,\text{TPI}_{500} + 0.4\,\text{TPI}_{2500}}{40\text{ m}}, -1.5, +1.0\right)$$
   with $\gamma_{\text{CAP}}$ fitted via Leave-One-Station-Out CV across our 83 `GHCNh` stations plus `FAWN` 60 cm sensors (yielding 0 C during windy advective freezes and explicit frost-hollow penalties on clear calm nights).
4. **Cold-tail Quantile Delta Mapping (QDM) and IANA local civil-day rescaling:** Fit seasonal cold-anomaly variance inflation $\alpha_\sigma(|\text{lat}|, d_{\text{coast}}, m) \in [1.0, 1.35]$ on odd years across high-coverage `GHCNh` + `FAWN` + `INMET` stations (blended smoothly within 25 to 30 km where a verified station exists, printing a **"Nearest verified station truth"** badge with distance, elevation delta, and bias):
   $$T_{\min,d}^* = \overline{T}_{\min,d}^{\text{MERRA2}}(c^*) + \Delta_{\text{clim},\min}(d) + \alpha_\sigma\bigl(T_{\min,d}^{\text{MERRA2}}(c^*) - \overline{T}_{\min,d}^{\text{MERRA2}}(c^*)\bigr) + \Delta_{\text{CAP},d}$$
   Map UTC hours into exact IANA local civil days via `timezonefinder` (fixing the UTC-vs-local misalignment in `production.py:388-456`) using affine diurnal rescaling onto $[T_{\min,d}^*, T_{\max,d}^*]$ while preserving dewpoint depression $T_h - T_{\text{dew},h} \ge 0$.

### Tier 1: High-resolution blueberry-belt precipitation (`<= 60 GB`, Phase 3)

MERRA-2 55 km daily rainfall smears convective storms (`R^2 ~ 0.39` vs gauges), degrading harvest rain-splitting and rain-splash anthracnose estimates. In Phase 3, ingest cropped blueberry-belt daily precipitation from **5 km CHIRPS v3** (50 S to 50 N, public domain / CC BY) and **9 km AgERA5** (high-latitude NHB/lowbush belts, Copernicus License), strictly capped at `<= 60 GB` on `/media/fpt/fpt2`.

## 3. Layer 2: Biophysical phenology, evergreen planner, and dual-axis risks

### Eight clean cultivar archetypes (no silent guessing)

Expose **eight explicit user-selectable archetypes** (never merging mid-chill SHB with high-chill NHB, and never conflating biennial wild lowbush with annual planted half-high), paired with a compatibility summary across all eight groups:

| Archetype ID | Reference cultivars | Chill regime (Dynamic Model CP) | Thermal & floral induction backbone | Benchmark failure resolved |
|---|---|---|---|---|
| `shb_evergreen_sd` | Arcadia, Biloxi, Ventura, Emerald (evergreen) | 0 to 12 CP (short-day <= 12.6 h + cool-T FBI) | Pruning-anchored cycle + continuous $r_{\text{ind}}$ + AgMIP ripening | Arcadia, Chao, Olmos, Ica, Mexico, Morocco, covered Huelva, Mengzi |
| `shb_evergreen_dn` | FL16-64 type, Sekoya Pop (day-neutral/low-FBI) | 0 CP (weak photoperiod cue; heat ceiling > 28-30 C) | Pruning-anchored continuous cycle | Guasca Colombia, Ecuador Andes, heat-tolerant Peru lines |
| `shb_low_decid` | Emerald, Jewel, Farthing, Meadowlark, Optimus | 15 to 30 CP | Clean-room PhenoFlex + Cannell-Smith, FDP 60-80 d | Waldo, Citra, Alma, Papanduva, Odemira, Coffs Harbour |
| `shb_mid_bridge` | Star, O'Neal, Legacy | 30 to 45 CP (-15 to -24 C dormant LT50) | PhenoFlex + Cannell-Smith, FDP 60-75 d | Burgaw (ends 29 Dec budbreak!), coastal NC/GA, Maule Chile |
| `nhb_early_mid` | Duke, Draper, Bluecrop | 50 to 70 CP (-26 to -34 C dormant LT50) | PhenoFlex + Cannell-Smith, NHB base T, FDP 60-78 d | Vechta, Lublin, Michigan, NJ, WA/OR, Tasmania |
| `nhb_late` | Liberty, Aurora, Elliott | 60 to 80 CP | PhenoFlex + Cannell-Smith, long Stage II FDP 75-95 d | Late PNW, BC, northern Europe, southern Chile |
| `rabbiteye` | Brightwell, Climax, Premier, Powderblue | 30 to 50 CP | PhenoFlex + Cannell-Smith, FDP 75-95 d (NeSmith, 2006) | Pelotas Brazil (fixes 6-7 wk early miss), Tallahassee, GA RE |
| `boreal_lowbush_halfhigh` | *V. angustifolium* (`wild_biennial`) vs Northblue, Alvar (`halfhigh_annual [Exploratory]`) | 60 to 85 CP | Explicit biennial sprout/crop vs annual bush sub-mode; CIPRA base 0 C (554 bloom / 1,516 ripe) | Cherryfield ME, Lac-Saint-Jean QC, Naantali Finland |

*(Half-high carries an explicit `Exploratory` badge until controlled half-high forcing curves exist.)*

### Continuous chill-forcing coupling with fixed Arrhenius constants

Run **Dynamic Model Chill Portions (`CP`)** from `1 Oct` (North) / `1 Apr` (South) with all **six Fishman-Erez Arrhenius constants held fixed** (preventing the 12-parameter `PhenoFlex` overfitting shown by Fernandez et al., 2022, and keeping runtime to `~12 ms` per pin), while reporting bounded `0 to 7.2 C` Chill Hours cleanly beside `CP` across every tab. Couple $C(t)$ smoothly to hourly Yan-Hunt Beta bud forcing $f_\beta(T_t)$ using **both** the `PhenoFlex` sigmoid gate $w_g(C)$ and the **Cannell-Smith exponential forcing reduction** $H^*(C)$:

$$w_g(C) = \frac{1}{1 + \exp[-s_{1,g}(C - C_{\text{crit},g})]}, \qquad \frac{dS_{\text{bud}}}{dt} = \frac{w_g(C(t))\,f_\beta(T_t; T_{\min,\text{bud},g}, 24^\circ\text{C}, 36^\circ\text{C})}{H_{\min,g} + H_{\text{span},g}\exp[-\kappa_g \max(0, C(t) - C_{\text{crit},g})]}$$

This eliminates Burgaw's 29 December budbreak, captures partial-chill bloom delay (Kirk and Isaacs, 2012: 291 vs 420 GDD), and fixes maritime Tasmania (`91.2 CP`), George (`33.2 CP`), Waikato (`85.5 CP`), and Papanduva (`28.6 CP` matching Waldo `31.0 CP`).

### Resolving coastal Peru ripening via AgMIP nested ablation (zero hand-tuned multipliers)

Instead of inventing uncalibrated respiration or leaf-sink scalars to force Chao to 106 days, separate the two physical processes cleanly and test them with blind **AgMIP nested AICc ablation** (Wallach et al., 2025):
1. **Separate cohort FDP from canopy dispersion:** Track **cohort physiological FDP (`F10 -> R10`)**, measured at 63 to 74 days (*desbreve*) in Viru/Jayanca, separately from **unchilled canopy bloom-wave dispersion (`F50 -> H50`, 110 to 145 days)** caused by 14-to-20-week multi-flush evergreen flowering.
2. **Compete two parsimonious ripening rate models blindly on LORO:**
   - **Model M0 (Thermal Beta ceiling):** $\Delta S_{\text{fr},d} = \frac{1}{D_{\min,g}} \cdot \frac{1}{24}\sum_h f_\beta(T_{d,h}; 7^\circ\text{C}, 25.5^\circ\text{C}, 37^\circ\text{C})$.
   - **Model M1 (Photothermal Beta):** $\Delta S_{\text{fr},d} = \text{M0} \cdot \frac{R_{s,d}}{R_{s,d} + K_R}$ (one extra radiation half-saturation parameter $K_R$, directly contrasting overcast *garua* Chao against sunny Brasilia's 51-day summer 'Biloxi' cohorts in Miranda et al., 2025).
   Keep `M1` **only** if blind Leave-One-Region-Out validation improves by $\Delta\text{AICc} \ge 4$ and cuts Peruvian/Brazilian MAE.

### Offline Hierarchical Bayesian partial pooling

Fit only 3 to 4 identifiable parameters per cultivar/archetype offline using `PyMC` / `NumPyro` NUTS with Student-$t_{\nu=5}$ observation errors and explicit management covariates (separating HCN-treated trials like Kovaleski 2015 from untreated open fields, and adding a commercial picking lag $\delta_{\text{pick}}$ separating physiological `R50` from NASS/AMS `H50`). Export **`K = 64 to 100` thinned posterior draws** (`<250 KB` JSON) so online queries run vectorized NumPy across `K` draws x 15 winters in **`<40 ms`**, emitting calibrated `10th / 50th / 90th` percentile intervals that propagate both weather spread and parameter uncertainty `[Inference]`.

### Pruning-anchored evergreen FBI planner (retiring the `23.44` degree cliff & 8D Pareto scan)

Replace the unanchored 24-date scan and astronomical `23.44` degree latitude cliff with a continuous **photoperiod x night-temperature floral induction gate** (Spann et al., 2004; Benevenute et al., 2025) after pruning -> ~15 d budbreak -> shoot cessation:

$$r_{\text{ind},d} = \frac{1}{1 + \exp[k_L(P_d - P_{\text{crit},c})]} \cdot \frac{1}{1 + \exp[\alpha_T(T_{\text{eff},d} - T_{\text{ind,crit},c})]}, \qquad T_{\text{eff},d} = 0.6\,T_{\min,d}^* + 0.4\,T_{\text{mean},d}^*$$

requiring $\sum r_{\text{ind},d} \ge 28$ inductive days within 90 days of shoot arrest (mechanically flagging 2023 El Nino failure in Olmos and Chao while keeping cooler Ica and day-neutral/zero-chill 'Sekoya Pop' viable). This classifies every land coordinate cleanly into four regimes:
- **Deciduous (`>= 25 CP` in >= 10/15 winters):** Winter dormancy calendar.
- **Semi-evergreen (`10 to 25 CP` or recurring <= -2.2 C defoliating freezes):** Shows dormant calendar plus covered-evergreen sensitivity.
- **Seasonal Evergreen (`<10 CP`, inductive window confined to 3 to 6 autumn/winter months: Arcadia, Huelva, Agadir, Michoacan, Western Cape):** Recommends **latest post-harvest hedging date** so new shoots mature before autumn short days, plus autumn leaf-rust alerts. Never claims year-round harvest.
- **Programmable Evergreen (`<10 CP`, inductive >= 8 months: Chao, Olmos, Ica, Guasca, Harare):** Runs **140-to-190-day backward pruning-date search** targeting grower-selected market weeks, guarded by a **>30 C *Lasiodiplodia* hot-pruning dieback check** and **user observed biofix override**, scored transparently on three visible pillars (Induction %, Joint Crop-Loss %, Chronic Pressure) instead of opaque 8D Pareto dominance.

### Dual-axis risks, FAWN freeze physics, establishment planting, and UF climate analogues

1. **Dual-Axis Expected Frequency x Severity Yield-Loss Index (YLI):**
   - **Tier 1 (Acute Crop-Loss Perils, always shown even at 15% to 49% recurrence!):** Dynamic 6-stage Freeze Degree-Hours over local nights (**overlapping petal-fall/green-fruit `-1.1 to 0.0 C` from `F50` onward**), paired with **FAWN psychrometric wet-bulb and wind (`u_10 > 4.5 m/s`) sprinkler-failure check**; unconditional cycle completion rate (`n_complete / N_total`) and `p10` Safe Winter Chill deficit; bloom heat (`>= 32 C`) and **sunlit berry superheating** (`>= 41-43 C` green / `45-48 C` ripe); and evergreen induction failure. Waldo's `4/15` (`26.7%`) flowering freeze is never hidden again.
   - **Tier 2 (Chronic Quality & Management Pressures):** **48-to-72-hour storm / dry-then-wet rain-splitting surges** calibrated empirically against **USDA RMA Excess Moisture (code 31)** across 32 counties (cutting saturation from 78%-83% down to `<= 35%`); **rain-splash-gated *Colletotrichum* anthracnose** (Miles et al., 2013 + Wilson et al., 1990) decoupled from **clamped `[0, 35] C` high-RH *Botrytis***, **chill-gated NHB mummy berry** (Scherm et al., 2001), ***Exobasidium maculosum***, and evergreen **leaf rust (*Thekopsora minima*, Pfister et al., 2004, UF `PP385`)**; and **weather-complete cohort bee foraging** (*Apis* `>= 15 C` [12.8 C floor], wind `< 6.7 m/s`, rain `= 0`, `Rs > 200 W/m^2`; *Bombus* `>= 9 C` under tunnels; Tuell and Isaacs, 2010).
2. **Establishment planting window (replacing `budbreak - 105..-30 d`):** Compute autumn and spring nursery-liner establishment windows where 30-day rolling soil-proxy temperature sits in **`12 to 25 C`**, hard freeze (`<= -4 C` leafy / `<= -9 C` dormant) is `<10%`, and peak flood months are avoided, displayed beside **Admin-polygon-matched commercial extension guides** (UF `HS1525`, UGA, Embrapa, OSU).
3. **UF trial-envelope Mahalanobis `sigma` badge (`Mahony et al., 2017`):** Restores `REQUIREMENTS.md`'s closest UF environments and reference-envelope check cleanly in 25 lines of NumPy on derived agroclimatic features (`CP_p10`, bloom FDH, berry heat hours, 3-day harvest rain), labeling every pin **Inside (`<2 sigma`)**, **On the edge (`2 to 3 sigma`)**, or **Outside (`>3 sigma`)** without fabricating a composite suitability score.

## 4. Layer 3: Mechanistic `management.py` and three-tier soil stack

### Pre-phenology setup physics (always returned beside open-field baseline)

Switching setup (`open_ground`, `tunnel_ground`, `open_pots`, `tunnel_pots`) transforms hourly/daily weather *before* running Layer 2 and returns both `open_field_baseline` and `selected_setup` side by side with parameter citations and confidence badges:
- **Vented high tunnels (with optional rain-shelter / IR-film / heated toggles):** Daytime solar lift $\Delta T_{\text{raw},d} = 0.65 \cdot 0.75 R_{s,d} / (1 + 0.25 u_{10,d})$ scaled back to 35% above side-vent threshold `26 C` (reproducing 2-to-5-week harvest advance at Huelva, Florida, and Mississippi while tracking spring heat spikes; Li and Bi, 2019). Passive unheated clear PE keeps **conservative `Delta T_min = 0.0 C` on clear calm radiation nights** (`+0.8 C` cloudy; Ogden and van Iersel, 2009), lifting `+1.6 to +2.2 C` only when IR-barrier film is explicitly toggled. Flags **hurricane-belt tunnel limits** (Florida, IBO `2026 p. 113`) and winter wind-collapse zones. Sets rain-splash anthracnose to 0, elevates enclosed morning RH (`+8%` *Botrytis* watch), reduces PAR 25%, retains a **lateral root-splitting warning** (`>= 30 mm/d`) on `tunnel + ground`, and triggers `managed_bumblebee_required`.
- **Containers / soilless potting mix (`open_pots`, `tunnel_pots`):** Bypasses native soil warnings; models sunlit pot-wall root heating $T_{\text{root,max}} = T_{\max}^* + \alpha_{\text{pot}} \cdot 0.75 R_{s,d}(1 - f_{\text{shade}})$ ($\alpha_{\text{pot}} = 0.90$ black vs `0.35` white-on-black), flagging **container root heat (`>= 38 C`)** and **winter root freeze (`<= -5 C`)**; recommends **35 to 40 L white bags** to avoid year 7 to 8 25 L pot die-off (IBO `2024 pr. p. 28`); and replaces meteorological dry spells with `<24 h` fertigation/power backup and water $\text{EC}_w < 0.75\text{ dS/m}$ checks.

### Three-tier commercial-safe soil stack (retiring stalled SoilGrids WCS)

1. **Tier 1 (Highest priority): Grower Soil & Water Lab Override Form.** Users type lab `pH`, `OM %`, soil `ECe`, free `CaCO3 %`, clay/sand %, water-table depth, and water `ECw` / bicarbonates. Returns OSU `EM 8918` texture-buffered sulfur rates, the **`0.32 kg S / kg CaCO3` (`7.17 to 8.65 t S/ha` per 1% `CaCO3`)** calcareous containerization gate (triggering pots above `pH 6.5` or `CaCO3 > 0.5-1.0%`), raised-bed *Phytophthora* drainage alerts (`clay > 20-30%` / water table `< 45-60 cm`), and **UF `HS216`'s `-1.5 to -2.8 C` radiative freeze penalty** whenever milled pine-bark beds are prescribed.
2. **Tier 2 (US, `10 to 30 m`): USDA NRCS SSURGO SDA REST API (Public Domain)** cached locally by `mukey` (`<300 ms` live, `<2 ms` cached).
3. **Tier 3 (Global baseline, `<5 ms` local read): Local `1 km SoilGrids 2.0` + `1 km ISRIC Global Soil Salinity ECe` COGs (`~2.0 GB` total, `CC BY 4.0`) + `/vsicurl/` `250 m SoilGrids` pin cache.** Replaces the permanently blocked WCS scraper (`157/630`) and the `1e-7` deg lookup bug without spending `40 to 180 GB` storing global 250 m SoilGrids locally. Classifies every mapped soil axis honestly as **Pass**, **Uncertain (soil test required)**, or **High likelihood of constraint** using `[Q0.05, mean, Q0.95]` intervals (Poggio et al., 2021). **Hard ban on `HWSD v2.0` (`CC BY-NC-SA`).**

## 5. Pre-registered validation protocol and two-tier ship gates

Lock the SHA-256 hash of `config/validation/preregistration_v4.yaml` before fitting any parameter. Calibrate strictly on **odd years** (`2011, 2013, ..., 2025`); score **once** on **blind even years** (`2012, ..., 2024`, keeping already-examined 2022 freezes as a separate sanity check), **8 geographic Leave-One-Region-Out (LORO) folds** grouped by grid cell, and **5 extreme shock years** (`Mar 2017 SE freeze`, `Mar 2022 SE freeze`, `Jun 2021 PNW heat dome`, `2023 Peru El Nino`, `Oct 2022 Waikato/Nuble frosts`).

| Track | Blind ground-truth dataset | Current v3 baseline | Primary ship gate | Stretch gate |
|---|---|---|---|---|
| **1. Weather downscaling** | Even years across `84` `station-truth` pairs (`63` `GHCNh` + `FAWN` + `INMET`) | Tmin p95 bias `+2.84 C` (`+4.92 C` freeze nights); Hamilton 0/51, Devonport 0/25 | Downscaled `Tmin MAE <= 1.0 C` (station-anchored `|MBE| <= 0.5 C`); frost `<=0 C` `POD >= 0.65` (`FAR <= 0.35`) | `Tmin MAE <= 0.85 C`; coastal/mountain chill error `<= 90 h` |
| **2. Cultivar & NHB/RE/lowbush phenology** | Even yrs + LORO on ~45 US Plant Patents, ARS Poplarville (`187` lines, `CC0`), `USA-NPN` (`CC BY`), UMaine, Dutch `VBB`, `GA NASS` (`2011-25`), `USDA AMS`, `ODEPA`/`Comext` | SHB bloom 14/20, harv 26/30; NHB 3-6 wk late; Pelotas 6-7 wk early; 0/3 cool pins | `F50 MAE <= 9.5 d`; `H50 MAE <= 11.5 d`; interannual `rho >= 0.55`; `80%` PI coverage `72% to 88%` | Station-anchored `F50 MAE <= 7.0 d`; `GA NASS H50 MAE <= 8.0 d` (`rho >= 0.70`) |
| **3. Evergreen FBI & pruning** | Leave-One-Valley-Out on 6 `UNALM/UNS` theses + `SENAMHI` (`337` records, internal) + 16 scan sites + 2023 El Nino | Chao 46 d ripening; recall 0.78 / prec 0.76; 2023 El Nino missed | LORO bloom & 1st pick `<= 21 d` at `>= 75%` sites; harvest recall `>= 0.80` / prec `>= 0.78`; Chao bloom Apr-May; **2023 El Nino flagged at Olmos & Chao, NOT Ica** | Prune-to-bloom `MAE <= 10 d`; cohort `F10->R10 <= 14 d`; AgMIP `M1` wins only if `Delta AICc >= 4` |
| **4. Risks vs 32 RMA counties** | Blind even years across all **`32` qualifying APH counties (`434` county-seasons in CA, FL, GA, MI, NC, NJ, OR, WA)** stratified by frost protection & species | Harvest rain saturates `28/36` (`77.8%`) / `34/41` (`82.9%`); freeze untested | 32-county freeze **`AUROC >= 0.75`** (`BSS >= 0.15`); excess-moisture site gate cut to **`<= 35%`** (`AUROC >= 0.65`); heat `AUROC >= 0.70` | Freeze **`AUROC >= 0.80`**; `>= 75%` of freeze claims inside modelled bud/bloom/green-fruit months |
| **5. System class & planting** | 46 SHB benchmark sites + commercial guides (`HS1525`, UGA, Embrapa, OSU) | System `35/46` (`76.1%`); planting recall `0.216` (`0.254` all 21) | System exact **`>= 40/46 (>= 87%)`**; establishment planting recall **`>= 0.75`** | System exact `>= 41/46 (89%)` |

## 6. Layer 4: Firewalled RAG v2, trustworthy UX, and two-stage public launch

### Evidence & RAG v2 firewall (port `8810+`, zero leakage into weather math)

1. **Hard deterministic firewall:** A CI AST import test (`tests/test_firewall_imports.py`) fails the build if `pipelines/weather/` imports `evidence`, `rag`, or `llm`. The Evidence API runs read-only (`mode=ro` SQLite FTS5 BM25, `<5 ms`) on a **verified free loopback port `127.0.0.1:8810+`** (never `8788` or occupied `8792`, checked via `ss -tln` preflight) or as a read-only FastAPI sub-app. LLMs never sit in the live calculation hot path; any future offline extraction or Q&A passes verbatim-quote and numeric-equivalence checks or abstains.
2. **Three-lane commercial rights split at build time:**
   - `evidence_public.sqlite` (`commercial_public`): IBO 2023 to 2026 (re-extracted `2024/report.pdf` fixing dropped bottom lines, expanded to cover `BR`, `PE-LAL`, `US-MI`, `US-NJ`, `AU-TAS`, `EG`, `TR`, `UA`, `GE`, `GB/NL/FR/IT`, and 2025-2026 shocks), USDA/NOAA public domain, `ODEPA CC BY`, `Eurostat Comext`, `USDA FAS GAIN`.
   - `evidence_internal.sqlite` (`research_internal`, UF/academic RBAC only): `UF/IFAS EDIS`, `HortScience` Register, `SENAMHI` (`terms_not_found`).
   - `blocked`: `FreshPlaza`, `Hortidaily` (`ai-input=no`), `IBO 2012/2022` verbatim text, withheld Chilean `RAN/INIA`.
3. **Admin-2 & setup-mismatch UX:** Upgrade geography to `geoBoundaries gbOpen` Admin-2 + sub-state `FL-NORTH/SOUTH` and `WA-EAST/WEST` polygons (retiring obsolete pre-2015 Moroccan polygons), wire the existing 9 evidence jobs into deterministic county/station cards, and render explicit **setup-mismatch badges** when regional evidence describes macrotunnels while the user inspects open field (`Huelva`).

### Trustworthy UX for breeders and commercial growers

- **YieldProphet natural frequencies & deciles:** Report **"Safe Winter Chill met in 14 of 15 historical winters"** and `p10 / p50 / p90` bloom/harvest bands stratified by ENSO phase (explicitly noting spring frost has zero forecast skill past 14 days).
- **Acute catastrophic perils band + RIMpro severity waves:** Display sub-50% lethal freezes (Waldo `4/15`) permanently above the fold beside continuous seasonal pressure waves.
- **Side-by-side Setup Comparison, Biofix Override, Accessible DOM, & Scout Loop:** Show `Open field` vs `Selected setup` deltas directly, let breeders enter observed pruning or 50% bloom dates, back every SVG chart with an accessible semantic HTML `<table>`, and add an authenticated **Breeder/Grower Scout Observation Form** (borrowing `innov8.ag` and `YieldProphet`) to collect dated ground truth continuously.

### Two-stage public commercial launch and costs (`[Inference]`)

Replace the global `BUSY` lock, raw-coordinate cache keys, double Zarr opens, per-request SHA-256 chunk hashing, and plain-HTTP `preview-ui.mjs` checks with a clean two-stage stack:
- **Stage 1: UF Institutional Hybrid Beta (`$11 to $65/mo`):** Keep existing UF server compute behind FastAPI + 4 Uvicorn workers + `SingleFlight` request coalescing + SQLite WAL cache + outbound Cloudflare Tunnel TLS 1.3 + Cloudflare Access (`<= 50` seats `$0` for UF breeders/licensees) + Cloudflare R2 static baseline tiles.
- **Stage 2: Public Commercial Launch (`$76 to $175/mo`):** Precompute default open-field global baselines (`~60k` cells `~1.5 GB`) and host them alongside self-hosted **Protomaps `planet.pmtiles`** (`~120 GB`, zero egress) on **Cloudflare R2 (`<50 ms` P95 global clicks)** so `/media/fpt/fpt2` never stores PMTiles. Route custom setup/soil/pruning/biofix/batch jobs to **FastAPI + Redis + ARQ async workers** (`POST /api/v2/analyses` -> `202 Accepted`) on 1 to 2 NVMe cloud nodes (`$65-$115/mo`) with Caddy TLS 1.3, submit-only Mapbox/HERE street geocoding (on top of `$0` GeoNames town search), and **3-tier OIDC RBAC** (`public_free`, `commercial_grower`, and `uf_breeder / uf_licensee` via UF GatorLink SAML protecting Part 3 private genotypes in encrypted PostgreSQL RLS).
