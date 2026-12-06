# AGENTS.md: Global Blueberry Recommendation

Project brief and working rules for every AI agent on this repository (Claude, Codex, Gemini in Antigravity, others). Antigravity truncates rule files above 24,000 bytes, so keep this file under 22 KB and put detail in the linked documents.

## 1. Working rules

### Start every task

Read this file, then `HANDOVER.md`, then the relevant runbook and source files. Inspect Git status and preserve unrelated changes. The handover records evidence, not permission to expand the task.

### Finish every completed request

The user authorizes ongoing GitHub updates for this project after each completed request, including scheduled work that materially advances it.

1. Update `HANDOVER.md` with the verified outcome, changed components, tests actually run, remaining work and blockers. Distinguish implementation from plans and acquisition from scientific validation. Keep it concise and current.
2. Add a dated entry at the top of `docs/PROGRESS_LOG.md` for material progress. Do not duplicate unchanged monitoring results.
3. Review the diff and scan it for secrets and private data: `git diff --cached -U0 | grep -nEif private/scan_patterns.txt` must print nothing. That file exists only on the user's Mac; elsewhere, ask the user for the list. Stage explicitly selected project code, tests and documentation only. Never use blanket staging for unknown files.
4. Commit and push to the existing project branch and configured origin. Check remote state first; never force-push, rewrite history or discard other contributors' work. If authentication, network or conflicts block publication, preserve local work and tell the user exactly what remains unpushed.
5. Verify the remote branch points to the resulting commit before saying the work is on GitHub. Report the commit in the final answer. A handover must not claim its own push succeeded before verification.

For read-only requests with no new project facts or changes, do not create empty commits. Report that no repository update was needed. This is an agent workflow, not an installed hook; every tool must read these instructions to follow it.

### Publication boundaries (the GitHub repository is public)

Never commit credentials, authentication files, environment secrets, bulk weather data, raw station archives, personal attachments, private breeding information or the names in `private/scan_patterns.txt`; refer to collaborators by role. Supervisor transcripts, supplied HTML reports, the original R workflows and IBO PDFs stay out of Git (locations in section 7). Keep downloads on the designated server. Do not include machine-local cache files. No paid services, logins, form submissions or bot-wall bypasses without the user's approval. Respect source terms: FreshPlaza and Hortidaily forbid AI input, and several trade sites forbid reproduction (`docs/research/2026-10-11/global/market-trade-industry.md`).

### Running services: never stop them

- Lab server, user `fpt`: `blueberry-ui-api` (API on 127.0.0.1:8787) and `blueberry-ui-web` (the app on port 8789) are systemd user units enabled at boot. The branch test copy `blueberry-test-api` (8791) and `blueberry-test-web` (8790) is not enabled at boot; start it again after a server reboot. Port 8788 belongs to another lab app.
- This Mac: an SSH tunnel loop to port 8787 and `node scripts/preview-ui.mjs` (http://127.0.0.1:5173/); commands in `docs/UI_RUNBOOK.md`. Start them again after a reboot.
- A brief `systemctl --user restart blueberry-ui-api` to deploy code is fine. Name new units `blueberry-<name>` and use free ports. Never touch other users' tmux sessions, crontabs or units without the `blueberry-` prefix. Keep at least 10 GiB free on the server root disk.

### Weather scope

Follow `DATA_ACQUISITION_HANDOFF.md` and `docs/weather/SERVER_RUNBOOK.md`. Do not restart completed global downloads or duplicate workers. Do not infer authorization for genotype models, paid services, global hourly acquisition or app deployment from the recurring weather task.

## 2. Goal

- **Product.** "Global Blueberry Recommendation" (working name) for the UF Blueberry Breeding Lab. A user picks any place on land and a growing setup (open field or tunnel, ground or pots). The tool returns four things: the production system the climate supports (evergreen, semi-evergreen or deciduous), the production window (planting, flowering, harvest), the top weather risks inside that window, and later a short ranked list of UF cultivars and advanced selections to trial. It recommends trials; it is not a "plant 20 hectares here" button.
- **Audience.** First the UF breeding program and its collaborators and licensees. The user's aim is a public, commercial-grade tool that anyone, including growers anywhere, can use.
- **Layers.** Climate, then management (setup and soil), then genotype, then prediction. Climate and management are formulas on weather. Genotype and prediction need breeding-program data (trial phenotypes, genomic and pedigree data) and are deferred as "Part 3".
- **Source of truth for the product:** `REQUIREMENTS.md`, built from working sessions with the methods supervisor (Paul), three stakeholder slides and hand-made reports for Papanduva, Brazil. Those reports define "done": the tool must produce the same kind of packet for any coordinate.
- **Claims.** It may say: inside, on the edge of or outside the reference envelope; the derived window and top weather watches; trial these lines. It may not say: this site will grow like Waldo; guaranteed chill or yield; a probability of commercial success.

## 3. What exists (December 2026)

- **Weather archive** (lab server): NASA POWER (MERRA-2) on a 0.5° × 0.625° grid. Global daily 2010–2025 (all 7,257 tiles) and land hourly temperature and dewpoint 2010–2025 (3,479 land blocks, 40.5 GB), both complete. Analyses use the 15 winters 2011–2025. Do not download again.
- **Model:** `pipelines/weather/production.py`, profile `stage_thermal_v3`, method `open-field-production-v3`.
  - Chill: hours below 7.2 °C from 1 November (1 April south of the equator); requirement 50 h (user decision, 2026-10-12). Dynamic Model chill portions are reported but not used.
  - Budbreak at 150 degree-days (base 7 °C) after chill is met. Bloom from 85 to 375 degree-days after budbreak; harvest from 633 to 1,242 after bloom starts; daily means capped at 30 °C.
  - Class: Deciduous at 300 chill hours or more; Evergreen below 100 h with warm winter-month tests; otherwise Semi-evergreen. A site needs a two-thirds majority of its winters.
  - The winter calendar runs only outside the tropics, for a known non-Evergreen class with at least 12 of 15 complete winters. Elsewhere a scan forces budbreak on 24 dates and keeps those with the least damaging weather.
  - Stage risks: bud freeze (−6.7 then −3.9 °C), bloom freeze (−2.2 °C), fruit frost (0 °C), fruit heat (35 °C), harvest rain (10 mm or more a day), hourly anthracnose and Botrytis infection indices, and bee-flight gaps (no hour of 12.8 °C or more). A risk is listed only if it occurs in at least half of 12 or more winters, with Wilson intervals.
  - Planting window: 105 to 30 days before modelled budbreak (the supervisor's R rule, unsourced, user-approved 2026-10-12).
  - Plain-language formulas: `docs/weather/production/formula_sheet.html`; settings with comment boxes: `docs/weather/production/model_formulas_for_breeder_review.html`.
- **API:** `pipelines/weather/location_api.py`, deployed in server `code/`, loopback only. `/api/analysis?latitude=&longitude=` (about 2 s, cached), `/api/places?q=` (GeoNames index of 5,170,300 places), `/api/health`.
- **App:** `dist/`. MapLibre world map with place search; tabs Overview, Season ribbon, Every winter, Season & exposures, Climate history, Soil & setup, Regional evidence, Methods & data; HTML and JSON report export. Live at http://fpt-server.ad.ufl.edu:8789/ for the UF network and VPN, with no login and plain HTTP.
- **Evidence layer:** `dist/evidence/ibo-regional-v1.json` has 156 records (67 events, 72 practices, 17 constraints) with 301 page citations from the IBO 2023 to 2026 reports, matched to the pin's country and region. Nine scheduled server jobs refresh USDA RMA crop-loss tables, NOAA Storm Events, GHCNh stations, a station-truth table, ODEPA (Chile), Eurostat Comext and SENAMHI (Peru) data (`pipelines/evidence/`, `docs/evidence/JOBS_RUNBOOK.md`). Weather calculations never read evidence. A citation-first retrieval (RAG) layer is designed in `docs/research/2026-10-11/architecture/rag_ingestion_architecture.md` but not built.
- **Benchmark:** `pipelines/weather/benchmark.py` compares model and published bloom and harvest months at 53 literature sites (`pipelines/weather/benchmark_sites.json`); report `docs/weather/benchmark/benchmark.html`.
- **Not built:** cultivar layer; tunnel and pot effects (the setup menu changes notes only); soil (157 of 630 SoilGrids records, acquisition blocked); field validation; station bias correction; login, HTTPS and multi-user jobs.
- **Waiting on branch `evergreen-analyses`:** a Year-round planner (per-year cycles, weekly hazards, market-window search, El Niño months). Test copy on port 8790; it waits for the user's test before merging.

## 4. How well it works, and where it fails

- Across the 46 benchmark sites that grow southern highbush, the harvest midpoint from the winter calendar falls in published months at 26 of 30 sites, and the bloom midpoint at 14 of 20. The scan covers 78% of published harvest months with 76% precision over 16 sites. The planting rule matches 22% of published planting months. The production class matches exactly at 35 of 46 sites.
- Known weaknesses:
  - The heat-sum constants translate the old Waldo calendar; none is fitted to observed bloom or harvest.
  - Evergreen and tropical systems: the scan assumes a crop can start on any day and ignores pruning, flower-bud induction (short days, cool nights) and markets. At Chao, Peru, the model ripens fruit in about 46 days against about 4 months observed. A proposed fix is in `docs/research/2026-10-18/evergreen_expert_review.html` (not approved).
  - Grid nights run warm: grid minimum temperatures are up to 2.9 °C above stations, and station frosts at Hamilton (New Zealand) and in central Chile are missed. Chill and freeze are undercounted.
  - One generic low-chill southern highbush: northern highbush bloom comes about 2 weeks late in Europe, and rabbiteye harvest too early at Pelotas, Brazil.
  - Tunnels, pots and soil change no number yet.
  - In the 2026-10-11 review, harvest rain ranked as a top risk at 34 of 41 winter-calendar sites, so the risk gate barely discriminates.

## 5. What the meetings decided

The raw transcripts are in `private/transcripts/` on this Mac; never commit them. Summaries:

- **August to September 2026, working sessions and slides** (`REQUIREMENTS.md`): two inputs and four outputs; store lean base weather and derive everything else; use 10 to 15 recent years, hourly if possible; download on the university server; the southeastern US is the reference belt; the genotype layer comes later and stays rule-based until breeding data exist; never invent cultivar lists.
- **2026-09-08:** defer cultivar and breeder data to Part 3 and finish the weather core first.
- **2026-09-12:** build open field + ground first, in steps: production window, production system, then the risks inside the window. Adapt the useful functions of the supervisor's R workflow to the downloaded data instead of running it. Its constants are his judgement; they can be tuned or exposed in the UI. Handle both hemispheres. Test on Waldo, then Florida to North Carolina, then Peru, Chile and Mexico. Then add tunnels and pots, which remove risks, and soil pH.
- **2026-09-16, River Valley review** (`docs/weather/SUPERVISOR_REVIEW_RIVER_VALLEY.md`): a weather event counts as a risk only if it falls inside the production window in about half of the winters or more. Rank disease weather. Add pollination-unfavourable days, warm mid-winter hours, berry-stage freeze and stage-specific dry spells. Use one planting window aligned with flowering and harvest. Ignore post-harvest problems and problems that management solves.
- **2026-10-13, growing setups and soil:** keep open field + ground as the base. Tunnel + ground, tunnel + pots and open field + pots should change the risks, possibly the production class (a tunnel may move a site one class toward evergreen) and the planting window. In-ground sites get soil warnings (pH, organic matter, salinity) with amendment advice such as pine bark; pots ignore native soil. Thresholds are to be set with a UF extension specialist, and the user is taking on soil data. Evidence to reconcile first (`docs/research/2026-09-21/06_management_layer.md`): tunnels advance harvest 2 to 5 weeks, unheated tunnels give little frost protection, and covers reduce but do not stop rain splitting.
- **User decisions since:** a 50-hour chill requirement; the supervisor's planting rule; a search-only location panel; worldwide town search; the aim of a public launch.

## 6. Open decisions (user and supervisor)

- Approve or change the evergreen planner plan after the expert review; merge the Year-round planner branch.
- Chill hours or chill portions as the trigger; cultivar classes and the cultivar list (breeding program).
- Tunnel effects as per-risk rules or as temperature offsets; soil warning thresholds.
- Login, HTTPS and public hosting; street-address search (self-hosted OpenStreetMap or a paid geocoder).
- Confirm or replace the 30- and 75-day planting offsets; a pre-registered US freeze validation; station bias correction.
- An interactive presentation deck planned on 2026-11-09, waiting for the go-ahead.

## 7. Where everything is

- **This Mac:** `/Users/whiterose/Documents/Weather_Claude`, the Git working copy.
- **GitHub (public):** https://github.com/SFP-team/Weather-Risk-Forecasting-System. `main` is current; `evergreen-analyses` holds the Year-round planner; the `cursor/*` branches hold older prototypes (Florida freeze app, analogue shortlist, recommendation engine) that are not the base for new work.
- **Lab server:** `fpt-server.ad.ufl.edu` (10.248.22.167), `ssh fpt@10.248.22.167`, reachable only from the UF network or VPN. Project root `/media/fpt/fpt2/Weather_Claude`:
  - `code/` deployed API and pipelines (flat), `ui/` deployed app, `test/` branch test copy, `env/` Python, `tools/node` Node 24;
  - `data/raw/` NASA POWER archives (56 GB), `data/normalized/` processed weather (18 GB), `data/reference/` GeoNames index and IBO reports, `data/evidence/` evidence-job data;
  - `config/` site registries, `state/` job state, `reports/` generated reports, `logs/`, `cache/location_api/` result cache.
- **IBO "Global State of the Blueberry Industry" reports** (server `data/reference/ibo_reports/<year>/`, each a PDF plus extracted `report.txt`): complete 2010 (USHBC precursor), 2022, 2023, 2024, 2025 and 2026; a 2016 data preview; 2012 public page only; 2021 missing (behind a registration form). Reviews are in `reviews/` there and in `docs/research/2026-10-05/`.
- **Private, git-ignored inputs on this Mac:** `private/` (meeting transcripts, scan patterns, README). At the repository root: the supervisor's R workflows `blueberry_climate_analog_workflow.R` and `southern_brazil_blueberry_climate_analogs.R`, four hand-made southern Brazil HTML reports, and `docs/report-2024.pdf`.

## 8. Reading map

1. `REQUIREMENTS.md`, `HANDOVER.md`, `docs/APP_USER_GUIDE.md`, `docs/presentation/platform_explained.html`.
2. Model: `docs/weather/production/formula_sheet.html`, `docs/weather/production/README.md`, then `pipelines/weather/production.py`, `planting.py` and `location_api.py`.
3. Accuracy: `docs/weather/benchmark/benchmark.html`, `docs/research/2026-10-12/event_checks_v2.md`, `docs/weather/VALIDATION_FINDINGS.md`.
4. Roadmap and research: `docs/research/2026-10-11/source_expansion_and_improvement_plan.md` (current roadmap; 824 sources and 174 extraction jobs), `docs/research/2026-10-11/regions/`, `docs/FUTURE_PLAN.md`, `docs/research/2026-09-21/`, `docs/weather/GLOBAL_PHENOLOGY_REVIEW.md`, `docs/weather/RISK_FACTOR_RESEARCH.md`.
5. The supervisor's R code: `docs/weather/R_FULL_CODE_REVIEW.md`, `docs/weather/PAUL_RECONCILIATION.md`, `docs/weather/R_ADAPTATION_PLAN.md`.
6. Evergreen systems: `docs/research/2026-10-18/evergreen_expert_review.html`.
7. Evidence and IBO: `docs/research/2026-10-05/ibo_integration_review.md` and the RAG design in section 3.
8. Operations: `docs/UI_RUNBOOK.md`, `docs/weather/SERVER_RUNBOOK.md`; history: `docs/PROGRESS_LOG.md`.

## 9. Checks

- Server tests: run `../env/bin/python -m unittest discover -p "test_*.py"` in a staging copy of server `code/` before deploying a change (`docs/UI_RUNBOOK.md`).
- App: `node --test tests/ui/` and `node --check` on each changed script in `dist/`.
- Deploy: copy reviewed files to server `code/` or `ui/`, confirm matching SHA-256, and restart only `blueberry-ui-api` after API changes.
