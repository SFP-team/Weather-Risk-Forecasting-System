# IBO report citations check (2026-12-06)

Checked: `ibo_reports_synthesis.md` in `docs/research/2026-12-06-gemini/`. A read-only check agent wrote this report; the coordinator saved it unchanged apart from typographic marks. The summary and what follows from it are in `../verification_review.md`.

I checked 104 items across the six sections and all eight editions. 73 are confirmed (70%), 23 partly hold, 3 are unsupported and 5 are wrong. Mostly the problems are page drift, numbers that are close but not in the source, and causes or extras the notes add. Five errors matter more. One of them, the "extraction defect" in the 2024 split-page file, is false and points the reader at the wrong problem.

**Method.** I split each server text file on form feeds, one chunk per PDF page. For the 2023 to 2025 two-page spreads, PDF page = floor(printed/2)+1. I confirmed this from the running headers in 2023 (pr. 28 is on PDF 15, pr. 209 on PDF 105) and from the page markers in the 2024 and 2025 split-page files. In 2022 and 2026 the printed page number equals the PDF page index; I spot-checked this on 2022 pp. 22 and 23 and 2026 pp. 40, 48, 285. The section 6 figures I recomputed from `dist/evidence/ibo-regional-v1.json`. The repo is untouched; I deleted both scratch folders, on this Mac and on the server.

## Verdicts

| claim (short) | where in the notes | verdict | evidence |
|---|---|---|---|
| 2023 licence | §1 table | CONFIRMED | Licence column on the right half of PDF 112 = pr. 223: "grants … worldwide, non-exclusive, royalty-free, sublicensable and transferable license to use, reproduce, distribute, prepare derivative works … for any purposes, whether public, private, commercial, or non-commercial." Derivative works and commercial use are both granted. |
| 2024 licence | §1 | CONFIRMED | Same wording on pr. 235 (PDF 118, right half). |
| 2025 licence | §1 | CONFIRMED | Same wording on pr. 280 (PDF 141, left half). |
| 2026 licence and attribution forms | §1 | CONFIRMED | Same wording on p. 285, plus the forms "Source: International Blueberry Organization (IBO)" and "Source: Agronometrics and IBO". |
| 2022 has no licence text | §1 | CONFIRMED | The only © line is an advertiser's, "© 2022 Cocogreen (UK) Ltd." on p. 41. |
| 2010 © USHBC, no reuse grant | §1 | CONFIRMED | "© 2011 U.S. Highbush Blueberry Council" in every page footer; no licence wording. |
| 2016 © IBO, no reuse grant | §1 | CONFIRMED | "© 2017 International Blueberry Organization" on slides 13 to 38. |
| 2012 "Copyright 2013 NABC, All Rights Reserved" | §1 | PARTLY | The pages carry "2013 North American Blueberry Council". "© All Rights Reserved" is Scribd page metadata, not part of the report. |
| 6.83-fold growth | §2 | CONFIRMED | 2,333.47 / (752.87 M lb × 0.4536 = 341.50 kt) = 6.833. |
| 2,333.47 kt; 303,076 ha; 257,971 ha; 9,045 kg/ha | §2 | CONFIRMED | 2026 pp. 40, 41, 43. The p. 43 metrics box prints 303,050 ha planted. |
| Fresh share 76.6%; 70.3% (2010); 65.0% (2016) | §2 | CONFIRMED | 1,787.05/2,333.47 = 76.6%; 529.3/752.87 = 70.3%; 425.5/655.0 = 65.0%. |
| 2008 row | §2 table | PARTLY | Tonnages match 2010 p. 43 converted (275.16, 176.96, 98.21, wild 130.09). 162,483 ac converts to 65,755 ha and 2016 slide 17 gives 65,696; 65,783 appears in neither. |
| 2010 row | §2 | PARTLY | 341.5, 240.1, 101.4 and wild 83.5 match. 190,983 ac = 77,288 ha, not 77,321. 189,484 ac = 76,681 ha; the 76,358 ha figure is printed on 2016 slide 17, not derived from the 2010 prose. |
| 2012 and 2016 rows | §2 | CONFIRMED | Slides 15 to 17 and 19 give 466.2, 303.9, 162.3, 140.4, 606.58, 92,926 and 655.0, 425.5, 229.5, 206.5, 861.55, 135,338. |
| 2020 row | §2 | CONFIRMED | 2023 pr. 28: 215,221 ha and 1,005.46 / 458.65 / 1,464.11. Wild 106.00 is on pr. 209 and combined 1,570.11 on PDF 107 (pr. 212 to 213), not pr. 208. |
| 2022 row | §2 | CONFIRMED | 2026 p. 40: 248,149 ha. 2025 pr. 33: 1,370.45 / 382.91 / 1,753.36; wild 195.70 (pr. 265); combined 1,949.06 (pr. 268). |
| 2023 and 2024 rows | §2 | CONFIRMED | 2026 pp. 40, 41, 263, 268: 267,891 ha and 1,745.19; 280,453 ha and 2,098.47; wild 177.98 and 166.65; combined 1,923.17 and 2,265.12. |
| 2025 row, wild 125.56 (−24.7%, 99.8% processed), 2,459.03 | §2 | CONFIRMED | 2026 p. 263: 125.27 of 125.56 processed. p. 268: 2,459.03. (166.65 − 125.56)/166.65 = 24.7%. |
| 2029 forecast above 3,360 kt (+1,030 kt) | §2 | CONFIRMED | 2026 p. 51: "pass 3.36 mil[lion]" and "roughly 1.03". |
| Region shares 85.6% (2010), 46.8%, 34.7%, 18.5% with their kt and ha | §2 | CONFIRMED | 644.7/752.87 = 85.6% (2010 p. 42); 2026 pp. 40, 41, 43. |
| Yield cap cut from 25,000 to 20,000 kg/ha after a +7.18% overshoot; Peru held flat | §2 | PARTLY | The cap was 25,000 in the 2025 edition (pr. 282) and is 20,000 on 2026 p. 287. The 7.18% is on p. 55, not the pages cited, and no page links the cap change to the overshoot. Peru held flat: pp. 52 and 288. |
| China 753.47 (565.58 / 187.89, 102,251 ha) and provinces | §2 top 10 | CONFIRMED | 2026 pp. 48, 49, 149: Yunnan 221.20, Guizhou 105.70, Liaoning 93.02, Sichuan 90.30, Shandong 57.44. |
| Peru 407.80 (382.90 / 24.90, 30,200 ha), exports 393.80, $2.49B, 34.6% | §2 | CONFIRMED | 2026 pp. 48, 49, 80. The $2.49B is on p. 71, outside the cited 75 to 80. |
| United States 340.53 and state figures | §2 | CONFIRMED | 2026 p. 97: WA 94.34, OR 78.11, GA 51.80, CA 36.29, MI 30.39, NC 19.33, NJ 15.88, FL 8.84. Maine wild 26.06 not checked. |
| Chile, Morocco, Canada, Spain, Mexico, Poland | §2 | CONFIRMED | pp. 48 to 50, 85, 116, 194, 201. Canada 31.71 + 51.56; BC 27.93 + 51.56 = 79.49; Huelva 4,700 ha is on p. 194. Poland imports 30.52 against exports 22.16. |
| South Africa 40.00, 42.79 (Berries ZA), 2,662 ha, 29.37 | §2 | PARTLY | 40.00, 2,662 and 29.37 confirmed (pp. 48, 49, 238). 42.79 does not appear anywhere in the 2026 text. |
| China 2023 fresh/process across three editions | §1.3 | CONFIRMED | 2024 pr. 118: 283.35/280.11. 2025 pr. 132: 434.87/128.67. 2026 p. 140: 405.53/130.45. |
| China 2024 total 698.66 to 638.58 | §1.3 | CONFIRMED | 2025 pr. 131; 2026 p. 48. |
| Serbia 2023 down 69% | §1.3 | CONFIRMED | 2024 pr. 172: 20.53 kt, 3,366 ha. 2025: 2,460 ha (pr. 195) and 6.27 kt (pr. 196). Drop is 69.5%. |
| `report_printed_pages.txt` drops lines on pr. 58, 61, 74, 85 | §1.4 | WRONG | Comparing tokens spread by spread: 0 numbers and 0 words of six or more letters from `report.txt` are missing on these pages. |
| SPINS table on pr. 87 missing | §1.4 | WRONG | The split-page file has both rows at lines 4205 to 4206: "Total Category $3,110,004,776 … Fresh Segment $2,969,891,405". |
| 239 printed pages against the manifest's 238 | §1.4 | PARTLY | The split-page file has numbered pages 2 to 239, which is 238 pages. The manifest's "all 238 printed pages" is consistent with that; the two numbers do not conflict. |
| Row swap on 2022 p. 22 | §1.4 | CONFIRMED | The US & Canada row (60,291 ha) carries fresh 382.51, which is South America's on p. 23. Eastern Europe carries 128.66, which is Southern Europe/N. Africa's. |
| 2025 pr. 25 prints 43.92 | §1.4 | CONFIRMED | Pr. 25: "came in at 43.92"; pr. 24 graphic: 43.29; 2026 p. 32: "43.29 in 2024 to 2025". |
| 2022 column on 2026 pp. 49 to 50 | §1.4 | CONFIRMED | Prints Chile 14.78, Morocco 1.48, Mexico 15.43. The regional tables give 85.18 (p. 64), 51.84 (p. 184) and 89.92 (p. 128). |
| 2024 pr. 224 column labels; 2025 pr. 32 282,193 against 279,012 | §1.4 | CONFIRMED | On pr. 224 the third column, labelled 2022, shows South America 389.20; 2026 gives 388.86 for 2023. 2025 pr. 32 has 282,193 ha and pr. 38 prose has 279,012. |
| "Cultivated" label (2023 pr. 28); Poland reclassified (2026 pp. 200, 229) | §1.2 | CONFIRMED | Text as cited. |
| Season-year rules (2022 p. 189, 2024 pr. 232, 2025 pr. 277, 2026 p. 280) | §1 | PARTLY | Correct in 2022, 2025 and 2026. 2024 pr. 232 still prints the "2021 … 2021/2022" example. |
| 42% price floor (pp. 16, 20, 272) | §3.1 | PARTLY | pp. 16 and 20: 104 weeks, "42% lower for standard". p. 272 has only the "floor/cliff" quote, not 42%. |
| Border prices $5.82 (2022) and $7.01 (2023) | §3.1 | UNSUPPORTED | p. 28 gives "$5.79 to $6.25" for 2016 to 2022 and "close to $7.00" for 2023 to 2024. |
| $6.64; $8.15, $6.80, $6.10; July $5.55, September $8.00; 1.1 Mt at +13.2% | §3.1 | CONFIRMED | 2026 pp. 28 and 29. |
| NPS 39.6, n = 1,120, 68 countries, producers 33.7, UK 60.5, Chile 45.9, Türkiye 5, South Africa 19.8; scores 3.83, 4.04, 4.28 | §3.2 | CONFIRMED | 2026 pp. 32 to 35. |
| Section 301 duties of 12.5% | §3.2 | PARTLY | p. 10: "12.5% on various goods of 60 countries, including blueberries from Peru, Chile and Morocco". "From 10%" and the Mexico/Canada exemption are not on p. 10 (USMCA appears on pp. 111 and 133). |
| Peru to Europe +34%; Chancay with 18 to 23 day transit | §3.2 | PARTLY | +34% is on p. 77 and Chancay on 2025 pr. 72. "18 to 23 day" was not found. |
| Pot die-off at years 7 to 8; 35 to 40 L pots | §3.3 | PARTLY | 2024 pr. 28: 25-litre pots, "pot die-off", "7-8 year mark", 40-litre pots. Pr. 114: Mexico at 25 to 30 L, 35 to 40 L preferred. Pr. 206 has nothing on this. 2025 pr. 253: "Western Cape … seven-year mark … slight drops in yield", with no mention of pots. |
| Rabobank on machine harvest (2025 pr. 18) | §3.3 | CONFIRMED | "Of the sample, only Morocco was listed as having a lower cost per kilogram than machine harvesting." |
| 48 MT/ha in Western Australia | §3.3 | PARTLY | Text is on pr. 155, not 156: "two-year-old plants yielding 48MT/ha" at a company headquartered in WA. The farm's location is not stated. |
| Florida hurricanes and 90% frost loss (2026 p. 113) | §3.3 | CONFIRMED | "Early evergreening … 90% crop loss … risk of hurricanes limits your ability to create a greenhouse environment with tunnel structures." |
| Dakhla greenhouses (p. 192) | §3.3 | CONFIRMED | "flat plastic … 'Canarian greenhouses' in what is a windy area", against "tall 'canary greenhouse'" for Agadir. |
| Northern China solar greenhouses (p. 153) | §3.3 | PARTLY | p. 153 confirms north-facing earthen walls and Bluecrop "during part of Yunnan's season". Jan to Apr is not stated. |
| Kenya (p. 246); Israel (p. 261); Romania €2.40 (p. 229) | §3.3 | CONFIRMED | Kenya: 12 hours of daylight plus pruning. Israel: "grown in pots … Kosher". Romania: €2.40 per kg against Duke. |
| Feb 2012 Iberia | §5 | CONFIRMED | 2012 p. 37: "cost 25% of all spring production in Iberia and delayed the peak … 15-20 days". |
| Jun/Nov 2021 PNW | §5 | PARTLY | "June 25-29", "up to 15%", "2,500 acres", "1,000 acres … two weeks … three weeks … 10 feet" all found (2022 pp. 71, 76). ">42 °C" was not found. |
| Mar 2022 Georgia/North Carolina | §5 | CONFIRMED | 2023 pr. 88 to 89: freeze March 12 and 13, "almost half", "15 million pounds". Georgia 43.15 to 24.49 is in the table on pr. 76 to 77. |
| NZ Oct 2022 / Feb 2023 | §5 | CONFIRMED | Pr. 132 to 133. The −55%/−22.7% figures are NZ exports to Australia, not Australian exports. |
| Chile Oct to Dec 2022 | §5 | CONFIRMED | Production −10.29% and exports −18% (PDF 32 to 34, i.e. pr. 62 to 67). |
| Peru 2023 | §5 | PARTLY | −22.0% (299.67 to 233.87), Cyclone Yaku, week 43 −49%, $1.676B and +19% confirmed. Ventura −50% and Biloxi −15% are on pr. 64, outside the cited 55 to 63. "+4 to +5 °C" was not found. |
| May 2023 BC/Oregon | §5 | CONFIRMED | Pr. 93: Oregon "poorest … in 25 years". Pr. 102: heat above 30° at bloom. Pr. 104: BC "104 million pounds … nearly 39%". |
| Namibia frost | §5 | CONFIRMED | 2025 pr. 242; 2026 p. 244: first frost "in 30 years". |
| Apr to May 2024 Poland | §5 | PARTLY | 2025 pr. 207 to 208: May frost, about 3 weeks early, "over 50% losses in some locations", −4 °C, about 20% off overall. "Lublin" was not found; Germany, Ukraine and Russia were not checked. |
| Jul to Sep 2024 South Africa and Georgia | §5 | PARTLY | Limpopo frost, Western Cape floods and nets down (pr. 247), Helene and snow (2026 p. 113) confirmed. The airfreight claim reverses the trend. |
| 2025 Romania, Liaoning, Maine/NB | §5 | CONFIRMED | 2026 p. 231: 30 to 50% off. p. 152: rain "double or triple". p. 265: Maine −39%, NB −53%. |
| Oct to Nov 2025 Cape Town | §5 | PARTLY | p. 251: about 60% more hours in port, 55 to 72 days, rejections. The source does not tie the NPS fall to rejections, and the NPS figure is on p. 33. |
| Nov 2025 to Apr 2026 multi-region row | §5 | CONFIRMED | Morocco 30 to 40% (p. 191). Spain April exports −28% (p. 198, not 197). Florida April "more than half" (p. 113). NZ 20% splits (p. 168). Poland "coldest in 15 years" (p. 214). |
| Peru cultivar shifts and 80 certified varieties (p. 78) | §4 | CONFIRMED | Mágica 1,223, Sekoya Pop 1,172, Rosita 515; Biloxi 667, Sekoya Beauty 550, Ventura 408; "total of 80 blueberry varieties". |
| La Libertad 90% to 50% | §4 | PARTLY | "about 50%" is confirmed. The earlier 90% is not on p. 78. |
| Lambayeque 24%, Ica 13% | §4 | WRONG | See the most consequential list below. |
| Chile red-light lines down to 2.7% | §4 | WRONG | See the most consequential list below. |
| Chile Legacy 30 MT/ha against Duke 10 MT/ha | §4 | UNSUPPORTED | Not found in 2026. |
| Chile Maule 37%, Ñuble 26% | §4 | PARTLY | p. 85: these are shares "of shipments", not area. |
| Mexico pruned −62% to −64% | §4 | PARTLY | p. 133: "64% volume reduction in the fall … between 2021 and 2024". −62% was not found. |
| Canada $2,500/ac grant and 1.5 kg per capita | §4 | PARTLY | 1.5 kg and 94% BC are confirmed (p. 121). $2,500 was not found on pp. 119 to 121. |
| Morocco Dakhla and Berkane; Senegal 4 to 200 ha | §4 | CONFIRMED | p. 193: "50-100ha", "100ha … 500ha". p. 246: "4ha trial … 200ha". |
| Egypt exports up 4.5× | §4 | PARTLY | p. 259 says "quadrupled to 1,450MT". |
| 77 of 156 records (49.4%) with no 2025/2026 citation | §6 | CONFIRMED | Recomputed 77/156 = 49.4%. |
| Citations by edition 127 (2024) and 46 (2026); 301 citations, 52 scopes | §6 | CONFIRMED | Citations: 2024 127, 2025 79, 2023 49, 2026 46. |
| 13 records cite only 2026; 23 country codes | §6 | CONFIRMED | 13 and 23. |
| No Brazil scope and no Peru La Libertad scope | §6 | CONFIRMED | Peru scopes are PE, PE-LAM and PE-ICA only; nothing for BR. |
| `cn-liaoning-monsoon-undated` "explicitly dated to summer 2025" | §6 | UNSUPPORTED | p. 152 gives no year. The record itself says "event year not specified". |

## Is "stale" fair?

Of the 77 records with no 2025/2026 citation, 38 are `event`, 31 are `practice` and 8 are `constraint`. Half of them are dated events, which do not go stale. "Stale" fits at most the 39 practice and constraint records, 25% of the registry, not 49%.

## Most consequential WRONG, PARTLY and UNSUPPORTED items

1. **WRONG: the 2024 split-page file is not defective.** The notes say it "silently drops lines … and all SPINS US retail Table 2 numbers on `p. 87`". The file has every number and word on pr. 58, 61, 74, 85 and 87, including "$3,110,004,776".
2. **WRONG: Peru regional shares.** The notes give "Lambayeque (24%) and Ica (13%)". 2026 p. 78 says "followed by Lambayeque and Ica with 26% and 10% respectively". The fall from 90% is unsupported.
3. **WRONG: Chile varieties.** The notes say "red-light lines down to 2.7%". On p. 84, 2.7% is export volume growth ("up 2.7% on the previous campaign"); "red light" does not occur in the 2026 text.
4. **PARTLY: the pot die-off story mixes sources.** The notes say "steep yield drops at years 7 to 8 in Mexico and Western Cape". 2024 pr. 28 states the die-off without naming countries. 2025 pr. 253 says Western Cape farms are "witnessing slight drops in yield", with no pots mentioned.
5. **PARTLY: South African airfreight.** The notes say "SA airfreight jumped to 39%". 2025 pr. 251 says it "lifted to 45% in 2023 and 39% in 2024", which is a fall.
6. **UNSUPPORTED: prices and other numbers not in the source.** $5.82 and $7.01 per kg, Berries ZA 42.79 kt, Legacy 30 against Duke 10 MT/ha, the Canadian $2,500/ac grant, "+4 to +5 °C", ">42 °C", "18 to 23 day" and "Lublin" were not found on the cited pages.
7. **Overstated framing in section 6.** Calling 49% of records "stale" is unfair because half are dated events. The Liaoning record is not "explicitly dated" to 2025.
8. **Page drift.** Many correct figures sit one or more pages away from the citation: Peru $2.49B on p. 71, WA 48 MT/ha on pr. 155, BC on pr. 104, Serbia 6.27 on pr. 196, Spain April on p. 198, 7.18% on p. 55.

**Trust verdict.** On this sample (73 of 104 confirmed, 70%), the synthesis is a broadly faithful reading of the reports' headline tables, licences and the large revisions between editions. It is not reliable at the level of individual numbers, pages or causes. About 30% of items need correction, and one "extraction defect" it reports does not exist. Check every figure against the page before reusing it.