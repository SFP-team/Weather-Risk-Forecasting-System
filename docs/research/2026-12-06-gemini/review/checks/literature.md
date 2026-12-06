# Literature and data-source check (2026-12-06)

Checked: `blueberry_expert_brief.md, proposed_solution.md and similar_tools.md` in `docs/research/2026-12-06-gemini/`. A read-only check agent wrote this report; the coordinator saved it unchanged apart from typographic marks. The summary and what follows from it are in `../verification_review.md`.

## 1. Summary

I gave a verdict to all 26 lettered items: **11 CONFIRMED** (a, b, d, f, g, h, k, q, s, v, w), **14 PARTLY** (e, i, j, l, m, n, o, p, r, t, u, x, y, z) and **1 WRONG** (c). Where only part of an item failed, the sub-claim is marked WRONG or UNSUPPORTED in the table.

I extracted **92 unique DOIs**: 86 from the brief, 6 from `similar_tools.md` and none from `proposed_solution.md`. **89 of 92 resolve to the cited paper.** Two resolve to a different paper (the Fernandez 2022 PhenoFlex DOI and the Banados and Strik 2006 DOI) and one does not resolve at all (the Darnell 1991 DOI).

Lookups went through Crossref, then doi.org, then OpenAlex where Crossref returned HTTP 429. "Full text" in the evidence column means I read the whole paper; "abstract" means I read only the abstract.

## 2. Lettered items

| claim (short) | where in the notes | verdict | evidence |
|---|---|---|---|
| a. Olmstead 2015: 0/25 genotypes reached ≥70% floral budbreak at 50 h, 3/25 at 100 h; 72% at 200 h | brief §2 "Dormancy states" | **CONFIRMED** (citation details wrong) | Full text, doi 10.71318/apom.2015.69.1.4, *J. Amer. Pomol. Soc.* 69(1):**4 to 10**, not "69:130". Design: 23 selections plus 'Emerald' and 'Primadonna', excised shoots, 0 to 7 °C chill hours. I counted genotypes ≥70% in the tables. Season 2 (2012 to 13) after 3 weeks of forcing: **0, 3, 10, 18 of 25** at 50, 100, 150 and 200 h (18/25 = 72%). Season 2 after 5 weeks: 3, 13, 18, 23. Season 1 (2011 to 12) after 3 weeks: 8, 17, 10, 12; after 5 weeks: 14, 23, 21, 14. The text says 36% of genotypes passed 70% after only 50 h in season 1, and that "no genotype… had a chilling requirement of 50 hours", with 3, 6 and 9 genotypes confirmed at 100, 150 and 200 h. The authors treat season 2 as more representative because the plants were older. The brief also cites this paper for leaf buds needing more chill than flower buds: **UNSUPPORTED**. The paper measured floral buds only and says vegetative buds still need evaluation. |
| b. Kirk & Isaacs 2012: field bloom at 291 GDD vs 420 GDD for greenhouse plants (base 7.1 to 8.0 °C) | brief §2, §4 table | **CONFIRMED** | Full text. "peak percent bloom occurred at 291 accumulated GDDs under field conditions compared with 420… greenhouse". Base temperatures 7.14 ('Duke') to 7.96 °C ('Liberty'). Two caveats. Greenhouse GDD were counted from removal from cold storage, not from 1 January. "Partially chilled" is the authors' suggested explanation, not a measured variable. |
| c. Fernandez 2022: 12-parameter PhenoFlex overfits on fewer than 25 site-years; fix the Dynamic Model constants; RMSE 3.6 to 4.2 d | brief §2; proposed_solution; similar_tools | **WRONG** | 10.1016/j.agrformet.2022.108822 is Drepper et al. 2022, pear frost risk in Belgium. The Fernandez, Schiffers, Urbach and Luedeling 2022 PhenoFlex paper is **10.1016/j.agrformet.2022.109020** (abstract). It fitted all 12 parameters on 59 seasons and reports RMSE 2.3 d without and 5.5 d with marginal warm winters. It contains no "<25 site-years" threshold and no advice to fix the Dynamic Model constants. Luedeling et al. 2021 (abstract) reports RMSE 3.8 d for apple and 4.0 d for pear. I found no "3.6 to 4.2 d" range. |
| d. Rogers 2026, Washington 'Duke': MAE 2.4/3.4/3.7 d, base 7 °C from 1 January | brief §1 and §4 tables; similar_tools | **CONFIRMED** | Full text, *HortTechnology* 36(4):562 to 564. MAE 2.4, 3.4 and 3.7 d (RMSE 2.75, 3.86, 4.25). Single-sine GDD from 1 January, base 7 °C with no upper threshold, cluster cross-validation. 10% bloom 19 Apr-3 May, peak 9 to 21 May. GDD came from daily max/min derived from hourly station data, not an hourly sine. |
| e. Spann 2004: 28 vs 21 °C, 8.6 vs 38.0 buds per plant (77% fewer) | brief §3 | **PARTLY** | Full text. The abstract gives no counts. Table 2, short days: 21 °C gave 43.7 (4 wk) and 32.4 (8 wk); 28 °C gave 0.0 and 17.2. Averaging the two durations gives 38.05 vs 8.6, a 77% reduction (my calculation). "Diverted carbon into vegetative shoots" is **WRONG**: temperature had no significant effect on cane length or organ dry weight, except lower old-cane dry weight at 28 °C. |
| f. Benevenute 2025: 'Arcadia' vs 'FL16-64'; 28/20 and 18/10 °C | brief §3 | **CONFIRMED** | Abstract. 'Arcadia' initiated buds only under shorter photoperiods and cooler temperatures. 'FL16-64' initiated buds under all photoperiods and both regimes and bypassed endodormancy. Volume number not checked. |
| g. Kovaleski 2015 F10/F50/F90; HCN; "(Tmax − Tmin)/2" | brief §4 table | **CONFIRMED** | Full text. Fig. 4 logistic fits: Emerald b0 = −3.3740, b1 = 0.0150; Jewel b0 = −4.6172, b1 = 0.0153. Inverting them gives Emerald 78.5/224.9/371.4 and Jewel 158.2/301.8/445.4 (my calculation). The text gives F50 as 225 and 302. Base 7 °C from 1 January; 1.5% hydrogen cyanamide applied in late December. The formula is printed as `[(Tmax - Tmin)/2] - Tbase`. |
| h. NeSmith 2012: 'Emerald' fruit development 82.8 d; range about 56 to 83 d | brief §1 table | **CONFIRMED** | Abstract. Range 56.2 d ('Southern Splendour') to 82.8 d ('Emerald'). |
| i. Norvell & Moore 1982: 1 and 12 °C both effective in 'Bluecrop' and 'Coville'; optimum near 6 °C; both chill hours and Utah units rejected | brief §2 | **PARTLY** | Full text. 1, 6 and 12 °C were tested only on 'Bluecrop' (Exp. 1). 'Coville' was field cuttings under natural chilling only. 1 and 12 °C were effective but less so than 6 °C. Neither the <7.2 °C model nor the Utah model was accurate, and the authors propose a modified Utah model (0.5 unit per hour at 1 °C). The endpoint was leaf bud break, not floral. |
| j. Ogden & van Iersel 2009: no frost protection; 0 to 1.5 °C colder, up to 5 °C; light cut 25% | brief §1 item 6, §6 | **PARTLY** | Full text. No freeze protection without heaters: confirmed. The paper says minimum temperatures "fell 1 to 5 °C below ambient" on numerous nights; "0 to 1.5 °C" is not in the paper. I found no 25% light-reduction figure (**UNSUPPORTED**). The paper does report Tmax raised 3 to 15 °C. |
| k. Li & Bi 2019: Tmax +3.2 to +10.4 °C, +568 GDD/yr, earlier harvest | brief §6 | **CONFIRMED** | Full text. +3.2 to 10.4 °C is for **monthly** maximum temperature. 2016: 4,751 GDD in the tunnel vs 4,183 outdoors, a difference of 568 (my calculation, monthly-mean GDD, base 7 °C, one year only). Harvest was 4 to 5 weeks earlier, compared with open-field **rabbiteye**, not the same cultivars grown outdoors. |
| l. Yang, Bryla & Strik 2019: berries 5 to 11 °C above air; damage at 41 to 43 °C green and 45 to 48 °C ripe | brief §7 | **PARTLY** | Full text. Berries were **7 to 11 °C** warmer than air. Tested berry temperatures were 42, 44, 46 and 48 °C, so 41 and 43 °C were not tested. Green-fruit damage appeared at every tested temperature within 1.5 to 2 h ('Aurora') or 3 to 3.5 h ('Elliott'). Blue fruit was damaged only at 46 and 48 °C. Cooling advice (>32 °C green, >35 °C ripening): confirmed. |
| m. Miles 2013: optimum 25 °C, R² 0.78 to 0.91; "strictly gated by rain or irrigation splash" | brief §7; similar_tools | **PARTLY** | Abstract. 25 °C optimum: confirmed. R² values: 0.89, 0.86, 0.90, 0.95, 0.90, 0.78, and 0.99/0.97 for the relative-humidity models, so the range is 0.78 to 0.99, not 0.78 to 0.91. "Strictly gated by splash" is **UNSUPPORTED**: the abstract does not say it, and it models infection as a function of relative humidity (R² 0.97). |
| n. Gama 2021: validation of the Blueberry Advisory System on Florida SHB; sprays cut 41 to 68% | brief §7; similar_tools | **PARTLY** | Full text (APS HTML). It is a validation on Florida SHB using the StAS/Wilson 1990 model. Sprays (model vs grower standard): Floral City 3 vs 3, LaBelle 4 vs 7 (−43%), Dade City 3 vs 3, Ft. Lonesome 6 vs 5 (+20%). "41 to 68%" is **WRONG**. The pathogen was mainly *C. gloeosporioides*. |
| o. Bulger 1987 / Wilson 1990 equation coefficients | brief §7 | **PARTLY** | The originals on apsnet are scanned with no extractable text, so the coefficients and fitting ranges are **NOT CHECKED** against them. The coefficients match the Florida Strawberry Advisory System (FLSAS) equations shown by NC State IPM (secondary source): −3.7 + .33W − .069WT + .005WT² − 9.3e-5WT³, and −4.268 − .0901W + .0294WT − 2.35e-5WT³. Thresholds 0.15/0.50 and 0.50/0.70 confirmed (NCSU, Gama). Wilson's abstract confirms the W, WT, WT², WT³ terms and testing up to 35 °C. Both studies are on strawberry. |
| p. Pfister 2004: *Thekopsora minima* optima 21.5/22.0 °C | brief §7 | **PARTLY** | Abstract. 21.5 °C (germination) and 22.0 °C (germ tube) confirmed, but measured on **Rhododendron 'White Lights'**, not blueberry. Growth was "reduced greatly", not halted, at 30 °C. The "≥7 h wetness near 24 °C" figure is not in the abstract. |
| q. Rowland 2008: 'Tifblue' lost 11 °C of hardiness in 3 d at 20 °C | brief §7 | **CONFIRMED** | Full text. "lost… 11.2 °C or 51%" in the first 3 days of deacclimation at 20 °C (excised shoots, 2000 pilot study). The link to Georgia's March 2017 freeze is not from the paper. |
| r. Luedeling & Brown 2011: no fixed CH/CP ratio; source of the 10th-percentile "Safe Winter Chill" | brief §2, §9 | **PARTLY** | Abstract. The CH/CP ratio ranges from 0 to 34: confirmed. Safe Winter Chill is used there (exceeded in 90% of years) but was **defined** in Luedeling, Zhang & Girvetz 2009, *PLoS ONE*, 10.1371/journal.pone.0006166, as "the 10% quantile". |
| s. Mahony 2017; Karger 2017 | proposed_solution; similar_tools | **CONFIRMED** (both exist) | Mahony, Cannon, Wang et al. 2017, *Global Change Biology*, 10.1111/gcb.13645 (novel-climate methods). Karger et al. 2017, *Sci. Data*, 10.1038/sdata.2017.122, describes CHELSA v1 (ERA-Interim, 1979 to 2013), not v2.1. |
| t. "Wallach et al. 2025", AgMIP nested AICc ablation | proposed_solution; execution plan | **PARTLY** | Wallach et al. 2025, *Eur. J. Agron.*, 10.1016/j.eja.2025.127659 (abstract): crop-model calibration using weighted least squares plus **forward regression with AICc to choose which parameters to calibrate**. The phenology-specific protocol is Wallach et al. **2023**, *Agron. Sustain. Dev.* 43:46. Neither describes comparing alternative model structures (M0 vs M1, "ablation"). |
| u. Hochman 2009 (Yield Prophet): natural frequencies; R² ≈ 0.71 | similar_tools | **PARTLY** | Full text (author-hosted PDF). Simulated yield accounted for "over 70%" of the variance in observed yield with measured soils and 42% with estimated soils. Nothing on natural frequencies or "12 of 15 winters" (**UNSUPPORTED**). The paper shows probability curves and quotes a farmer finding probabilities hard. |
| v. Obsie 2020 dataset is simulation output | similar_tools | **CONFIRMED** | Mendeley 10.17632/p5hvjzsvn8.1: data "generated by the Wild Blueberry Pollination Model, a spatially explicit simulation model". The "GAMA" platform detail is not checked. |
| w. Niedbała 2022: MAPE 12.48% | similar_tools | **CONFIRMED** | Abstract: XGBoost, MAPE 12.48%. |
| x. Peruvian theses (handles, authors, day counts) | brief §1 table, §3, §4 | **PARTLY** | All four exist with the cited authors and years (DSpace API plus PDFs). **6685** Mayta Aparicio 2024 (Virú, coded cultivars): no explicit "63 to 74 d"; phenology reported in weeks. **5694** Lira Chirif 2023: Table 3 gives pre-flowering 77, flowering/fruit set 85 and harvest **203 days after pruning**, so about 118 to 126 d from bloom to harvest, inside "110 to 145". **7508** Córdova Sandoval 2026 (Sekoya Pop, Olmos): pruning week 14 to first harvest week 34 (20 wk ≈ 140 d) and 17 wk (≈ 119 d), consistent with "119 to 140 d". **The word "Niño" does not appear**, so the claim that Sekoya Pop held flower set during the 2023 El Niño is UNSUPPORTED. **UNS 4306** Rodríguez Reyes 2023 ('Ventura', Jayanca): page exists; the hdl.handle.net resolver returned a server error. Its table gives "botón floral a flor to cosecha" **74 d** and "floración a cuaja to cosecha" 70 d. |
| y. Plant patents | brief §1 table | **PARTLY** | Google Patents: PP32186 = 'FCM14-052' (Fall Creek's catalogue sells it as Sekoya Pop) (confirmed); PP35896 = 'FL17-141' (Falcon per UF breeding site) (confirmed); **PP26780 = a New Guinea Impatiens ('Dueptbus14'), WRONG for Arcadia**; PP26313 = 'FL07-399' = Arcadia (confirmed); PP26312 = 'FL06-203' = Avanti (confirmed); PP32028 Optimus (confirmed); PP24606 Ventura (confirmed); PP10675 Star (confirmed); PP12165 Emerald (confirmed); PP11807 Jewel (confirmed); PP19341 Farthing (confirmed); PP15103 Draper (confirmed). |
| z. Data licences and counts | proposed_solution; similar_tools | **PARTLY** | **CHELSA v2.1:** dataset pages state CC0 1.0. Climatologies 1981 to 2010; monthly series 1979 to 2021; CHELSA-daily exists, 1941-01-01 to 2025-08-29 ("active (incomplete)"). **WorldClim:** non-commercial, no redistribution (confirmed). **USA-NPN:** CC BY 4.0 (confirmed). My API pull (2009 to 2026) gives 4,913 summary rows for *V. corymbosum* (all highbush, not "northern") and 2,727 for *V. angustifolium*. These are summary records per plant and phenophase, not raw observations, and are close to but not equal to 4,898 / 2,716. **ARS Poplarville:** exists (doi 10.15482/USDA.ADC/28339583.v1), 187 SHB genotypes, 2020 to 23, includes flowering and ripening dates and fruit development period; licence is **U.S. Public Domain**, not CC0. **AgERA5:** CC BY 4.0, **0.1°** (not "9 km"). **CHIRPS v3:** exists at 0.05°, 60°N-60°S; the CHC page calls it public domain and also CC BY 4.0. |

## 3. DOI table

All 92 DOIs extracted from the three files:

| DOI | resolves to (first author, year, venue) | flag |
|---|---|---|
| `10.1079/9781780647265.0000` | Retamales 2018, CABI book | match |
| `10.21273/JASHS.130.4.508` | Rowland 2005, JASHS | match |
| `10.21273/JASHS.133.3.427` | Brevis 2008, JASHS | match |
| `10.21273/HORTSCI.42.5.1131` | Ehlenfeldt 2007, HortScience | match |
| `10.21273/HORTSCI.22.3.371` | Lang 1987, HortScience | match |
| `10.21273/HORTSCI.37.3.539` | Williamson 2002, HortScience | match |
| `10.1590/1678-4324-2021190755` | Schuchovski 2021, Braz. Arch. Biol. Technol. | match |
| `10.21273/JASHS.107.1.54` | Norvell 1982, JASHS | match |
| `10.21273/HORTSCI.9.4.331` | Richardson 1974, HortScience | match |
| `10.1016/S0022-5193(87)80221-7` | Fishman 1987, J. Theor. Biol. | match |
| `10.1016/S0022-5193(87)80237-0` | Fishman 1987, J. Theor. Biol. | match |
| `10.17660/ActaHortic.1990.276.18` | Erez 1990, Acta Hortic. | match |
| `10.1007/s00484-010-0352-y` | Luedeling 2010, Int. J. Biometeorol. | match (online 2010, print 2011) |
| `10.2307/2403139` | Cannell 1983, J. Appl. Ecol. | match |
| `10.1006/jtbi.2000.2178` | Chuine 2000, J. Theor. Biol. | match |
| `10.21273/HORTSCI.47.9.1291` | Kirk 2012, HortScience | match |
| `10.1016/j.agrformet.2021.108491` | Luedeling 2021, Agric. For. Meteorol. | match |
| `10.1016/j.agrformet.2022.108822` | **Drepper 2022**, Agric. For. Meteorol. (pear frost, Belgium) | **MISMATCH** (cited as Fernandez 2022; correct DOI is …2022.109020) |
| `10.21273/HORTSCI.36.5.922` | Williamson 2001, HortScience | match |
| `10.1139/b61-151` | Hall 1961, Can. J. Bot. | match |
| `10.17660/ActaHortic.2006.715.7` | **Ballington 2006**, Acta Hortic. (rabbiteye taxonomy) | **MISMATCH** (cited as Bañados & Strik 2006) |
| `10.21273/JASHS.116.6.1147` | n/a | **DOES NOT RESOLVE** (404 at Crossref and doi.org; cited as Darnell 1991, which Spann 2004 lists as JASHS 116:856 to 860) |
| `10.21273/HORTSCI.38.2.192` | Spann 2003, HortScience | match |
| `10.21273/JASHS.129.3.294` | Spann 2004, JASHS | match |
| `10.1016/j.scienta.2025.114463` | Benevenute 2025, Sci. Hortic. | match |
| `10.21273/JASHS.140.1.38` | Kovaleski 2015, JASHS | match |
| `10.21273/HORTSCI.50.1.68` | Kovaleski 2015, HortScience | match |
| `10.21273/HORTSCI.27.7.783` | Lyrene 1992, HortScience | match |
| `10.1139/cjb-2024-0036` | Wichura 2024, Botany | match |
| `10.21273/HORTSCI.47.8.1014` | White 2012, HortScience | match |
| `10.3390/agriculture9040069` | Drummond 2019, Agriculture | match |
| `10.21273/HORTTECH05882-26` | Rogers 2026, HortTechnology | match |
| `10.1006/anbo.1999.0955` | Yan 1999, Ann. Bot. | match |
| `10.17660/ActaHortic.1986.184.7` | Anderson 1986, Acta Hortic. | match |
| `10.21273/JASHS.121.6.1132` | Darnell 1996, JASHS | match |
| `10.1016/j.scienta.2007.10.018` | Godoy 2008, Sci. Hortic. | match |
| `10.21273/JASHS.127.3.409` | Swain 2002, JASHS | match |
| `10.1016/j.scienta.2022.111493` | Steyn 2023, Sci. Hortic. | match |
| `10.21273/HORTSCI.34.4.607` | Maust 1999, HortScience | match |
| `10.21273/JASHS.126.4.386` | Swain 2001, JASHS | match |
| `10.21273/HORTSCI13639-18` | Li 2019, HortScience | match |
| `10.4067/S0718-58392015000400004` | Retamal-Salgado 2015, Chil. J. Agric. Res. | match |
| `10.21273/HORTTECH.22.5.700` | Santos 2012, HortTechnology | match |
| `10.1006/jaer.2000.0525` | Papadakis 2000, J. Agric. Eng. Res. | match |
| `10.21273/HORTSCI.44.7.1850` | Ogden 2009, HortScience | match |
| `10.1016/j.scienta.2013.02.012` | Lobos 2013, Sci. Hortic. | match |
| `10.21273/HORTSCI.43.2.567` | Marshall 2008, HortScience | match |
| `10.21273/HORTSCI12374-17` | Kingston 2017, HortScience | match |
| `10.21273/HORTSCI14640-19` | Kingston 2020, HortScience | match |
| `10.21273/HORTSCI.30.5.1029` | Spiers 1995, HortScience | match |
| `10.17660/ActaHortic.2023.1357.55` | Machado 2023, Acta Hortic. | match |
| `10.3390/agriculture15212185` | Nackley 2025, Agriculture | resolves; paper is on nursery container colour, not blueberry |
| `10.21273/HORTSCI.11.4.385` | Havis 1976, HortScience | match |
| `10.21273/JASHS.103.4.452` | Spiers 1978, JASHS | match |
| `10.21273/HORTSCI.43.7.1970` | Rowland 2008, HortScience | match |
| `10.21273/JASHS04650-19` | Yang 2019, JASHS | match |
| `10.21273/hortsci17075-23` | Walters 2023, HortScience | match |
| `10.21273/HORTSCI14427-19` | Yang 2019, HortScience | match |
| `10.3389/fpls.2019.01045` | Spinardi 2019, Front. Plant Sci. | match |
| `10.21273/HORTSCI.42.7.1551` | Marshall 2007, HortScience | match |
| `10.1094/Phyto-80-111` | Wilson 1990, Phytopathology | match |
| `10.1094/PDIS-09-20-1961-RE` | Gama 2021, Plant Dis. | match |
| `10.1111/ppa.12061` | Miles 2013, Plant Pathol. | match |
| `10.1094/Phyto-77-1225` | Bulger 1987, Phytopathology | match |
| `10.1094/PHYTO.2001.91.1.77` | Scherm 2001, Phytopathology | match |
| `10.1080/07060669109500935` | Hildebrand 1991, Can. J. Plant Pathol. | match |
| `10.3852/13-202` | Brewer 2014, Mycologia | match |
| `10.1094/PDIS-09-18-1534-RE` | Ingram 2019, Plant Dis. | match |
| `10.17660/ActaHortic.2017.1180.28` | Brannen 2017, Acta Hortic. | match |
| `10.1094/PDIS.2004.88.4.359` | Pfister 2004, Plant Dis. | match |
| `10.21273/HORTSCI.42.6.1463` | Bryla 2007, HortScience | match |
| `10.1094/PDIS-94-8-0966` | Wright 2010, Plant Dis. | match |
| `10.1016/j.agrformet.2007.09.011` | Sentelhas 2008, Agric. For. Meteorol. | match |
| `10.1093/aob/mch053` | Poonnachit 2004, Ann. Bot. | match |
| `10.17660/ActaHortic.2014.1017.49` | Machado 2014, Acta Hortic. | match |
| `10.21273/HORTSCI.50.3.479` | Vargas 2015, HortScience | match |
| `10.5194/soil-7-217-2021` | Poggio 2021, SOIL | match |
| `10.1093/aesa/81.3.419` | Cane 1988, Ann. Entomol. Soc. Am. | match |
| `10.1111/jen.12059` | Courcelles 2013, J. Appl. Entomol. | match |
| `10.1603/ec09387` | Tuell 2010, J. Econ. Entomol. | match |
| `10.4039/Ent134539-4` | Morandin 2002, Can. Entomol. | match |
| `10.21273/HORTSCI.41.7.1537` | Brevis 2006, HortScience | match |
| `10.3389/fsufs.2022.1006201` | DeVetter 2022, Front. Sustain. Food Syst. | match |
| `10.2307/2656734` | Dogterom 2000, Am. J. Bot. | match |
| `10.21273/JASHS.116.5.770` | Lang 1991, JASHS | match |
| `10.21273/HORTTECH.26.2.213` | Taber 2016, HortTechnology | match |
| `10.21273/HORTTECH.24.3.290` | Olmstead 2014, HortTechnology | match |
| `10.1016/j.postharvbio.2017.05.019` | Moggia 2017, Postharvest Biol. Technol. | match |
| `10.1016/j.compag.2020.105778` | Obsie 2020, Comput. Electron. Agric. | match |
| `10.17632/p5hvjzsvn8.1` | Qu 2020, Mendeley Data | match |
| `10.3390/agriculture12122089` | Niedbała 2022, Agriculture | match |
| `10.1071/CP09020` | Hochman 2009, Crop Pasture Sci. | match |

## 4. Citations with no trace, and numbers credited to the wrong source

**No trace found** (OpenAlex and web search; none of these had a DOI in the notes):
- Shine and Buchanan 1982 (effective chill up to 12 to 15 °C in rabbiteye)
- Maticorena and Escobedo 2024
- "Orga, 2021" (Villacurí pruning and harvest timing)
- Gómez Martínez 2010 (Los Reyes, Biloxi)

Medina et al. 2018, Oliveira et al. 2017 (Acta Hortic. 1180) and Miranda et al. 2025 do exist; I did not check their numbers.

**Numbers or claims credited to the wrong source:**
- **Arcadia patent:** USPP26780 is an Impatiens patent. Arcadia is PP26,313.
- **Fernandez 2022:** the cited DOI is a Belgian pear-frost paper. The real Fernandez 2022 PhenoFlex paper contains none of the overfitting claims attributed to it.
- **Safe Winter Chill:** defined in Luedeling et al. 2009 (*PLoS ONE*), not Luedeling and Brown 2011.
- **Thekopsora minima optima:** measured on Rhododendron, presented as blueberry rust biology.
- **Bulger and Wilson coefficients:** the values match the Florida Strawberry Advisory System as shown by NC State, which is a secondary source. Both original studies are on strawberry.
- **Karger 2017:** describes CHELSA v1, but is cited for v2.1 data.

## 5. Most consequential WRONG, PARTLY and UNSUPPORTED items

1. **(a) Olmstead 2015** bears directly on the app's assumption that 50 chill hours are enough. In the season the authors treat as representative (2012 to 13, 3 weeks of forcing), **0 of 25** genotypes reached ≥70% floral budbreak at 50 h, 3 at 100 h, 10 at 150 h and 18 (72%) at 200 h. The authors conclude that no genotype had a 50 h requirement. In the younger-plant season, 8 to 9 genotypes passed 70% at 50 h. The page reference is wrong (pp. 4 to 10), and the paper says nothing about vegetative buds.
2. **(c) PhenoFlex overfitting:** the "<25 site-years" rule and the advice to fix the six constants have no source. The DOI points to an unrelated paper, and the RMSE range is not in the abstracts I read.
3. **(n) Gama 2021:** "sprays cut 41 to 68%" is wrong. The fungicide program following the model used 3 vs 3, 4 vs 7, 3 vs 3 and 6 vs 5 sprays against the grower standard.
4. **(m) Miles 2013:** "strictly gated by rain or irrigation splash" is not in the paper, which also models infection as a function of relative humidity. This claim drives the proposed split between splash-borne anthracnose and humidity-driven Botrytis.
5. **(e) Spann 2004:** the 8.6 vs 38.0 counts are averages over the 4- and 8-week durations in Table 2, not reported values. The carbon-diversion claim is contradicted by the paper.
6. **(j) Ogden & van Iersel 2009:** the paper says 1 to 5 °C below ambient, not 0 to 1.5 °C, and gives no 25% light cut.
7. **(l) Yang, Bryla & Strik 2019:** berry excess over air was 7 to 11 °C; 41 and 43 °C were never tested.
8. **(y) Arcadia patent number** and **(z) Poplarville licence** (U.S. Public Domain, not CC0); the USA-NPN counts are summary records and cover all *V. corymbosum*, not northern highbush only.
9. **(u) Hochman 2009:** the natural-frequency presentation claim is unsupported; the R² ≈ 0.7 figure holds only with measured soil data.
10. **(x) Córdova 2026:** the El Niño resilience claim for Sekoya Pop is not in the thesis. "63 to 74 d" is supported only by the Rodríguez Reyes thesis (70 to 74 d), not by Mayta.

I left no files behind: the local scratch folder is deleted, and I made no changes to the repository or the lab server.