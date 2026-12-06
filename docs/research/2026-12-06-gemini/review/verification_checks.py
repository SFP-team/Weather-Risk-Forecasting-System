"""Checks behind verification_review.md. Read-only use of the archive, the saved analyses and the evidence tables.

Run on the server from a flat staging copy of code/ (never from code/ itself):
    rsync -a --exclude __pycache__ code/ tmp/<name>/stage/ && cd tmp/<name>/stage
    PYTHONDONTWRITEBYTECODE=1 ../../../env/bin/python verification_checks.py <poplarville.xlsx> > verification_checks.json

<poplarville.xlsx> is the public-domain USDA-ARS table "Phenotypic data -Agdata.xlsx"
(doi 10.15482/USDA.ADC/28339583.v1): flowering day, ripening day and fruit development period of
southern highbush genotypes at Poplarville, Mississippi, in 2021 and 2022. It is not stored in Git.
"""
import calendar, collections, datetime as dt, html, json, re, statistics, sys, warnings, zipfile
import numpy as np, pandas as pd, xarray as xr
import location_api as L
from postprocess import LandMask, extract
from production import analyse, PROFILES

warnings.filterwarnings('ignore')
ROOT = L.ROOT
REG = json.loads(L.BENCHMARK.read_text())
REG = {b['id']: b for b in (REG['sites'] if isinstance(REG, dict) else REG)}
SNAP = {(a['site'].get('benchmark_id') or a['site'].get('id')): a
        for a in json.loads((ROOT / 'reports/ui_snapshots.json').read_text())['sites'].values()}
TARGET = {'evergreen': 'E', 'deciduous': 'D', 'mixed': 'S', 'semi_evergreen': 'S'}  # benchmark scoring rule
# Benchmark pin -> county FIPS of the county that contains it.
COUNTY = {'us-fl-waldo': '12001', 'us-fl-plant-city': '12057', 'us-fl-groveland': '12069', 'us-fl-citra': '12083',
          'us-ga-alma': '13005', 'us-ga-homerville': '13065', 'us-nc-elizabethtown': '37017', 'us-nc-burgaw': '37141',
          'us-mi-grand-junction': '26159', 'us-nj-hammonton': '34001'}
LOSS_SHARE = 0.05   # a "loss year": freeze indemnity of at least 5% of the county's insured liability
FREEZE_C = -2.2
# Florida releases present in the Poplarville table, matched on the table's spelling.
FLORIDA = ['Emerald', 'Jewel', 'Star', 'Windsor', 'SantaFe', 'Farthing', 'Meadowlark', 'Arcadia', 'Avanti', 'SpringHigh', 'Snowchaser',
           'Sharpblue', 'Misty']


# ---------- 1. Production system from chill hours or chill portions ----------
def site_class(values, low, high):
    """Class held in at least two thirds of winters, else 'T' (no majority)."""
    counts = collections.Counter('E' if v < low else ('D' if v >= high else 'S') for v in values)
    name, n = counts.most_common(1)[0]
    return name if n * 3 >= 2 * len(values) else 'T'


def exact(rows, key, low, high):
    return sum(site_class(r[key], low, high) == TARGET[r['pub']] for r in rows)


def fit(rows, key, grid):
    """Best two cut-offs on these rows; the middle of the tied set, so the pick is not an edge."""
    best, pairs = -1, []
    for low in grid:
        for high in grid:
            if high <= low:
                continue
            n = exact(rows, key, low, high)
            if n > best:
                best, pairs = n, [(low, high)]
            elif n == best:
                pairs.append((low, high))
    low = sorted(p[0] for p in pairs)[len(pairs) // 2]
    highs = sorted(p[1] for p in pairs if p[0] == low)
    return best, low, highs[len(highs) // 2]


def class_rules():
    rows = []
    for b in REG.values():
        if 'SHB' not in b['species']:
            continue
        seasons = [w for w in SNAP[b['id']]['production']['seasons']
                   if w.get('chill_hours') is not None and w.get('chill_portions') is not None]
        rows.append({'id': b['id'], 'group': b.get('group'), 'country': b['country'], 'pub': b['production_system'],
                     'ch': [w['chill_hours'] for w in seasons], 'cp': [w['chill_portions'] for w in seasons]})
    grids = {'ch': list(range(0, 1501, 10)), 'cp': list(range(0, 101))}
    out = {'sites': len(rows), 'winters_per_site': sorted({len(r['ch']) for r in rows}),
           'app_chill_hour_cutoffs_100_300': exact(rows, 'ch', 100, 300),
           'gemini_chill_portion_cutoffs_10_25_per_winter': exact(rows, 'cp', 10, 25),
           'gemini_cutoffs_on_15_year_mean': sum(
               ('E' if statistics.mean(r['cp']) < 10 else 'D' if statistics.mean(r['cp']) >= 25 else 'S') == TARGET[r['pub']]
               for r in rows),
           'gemini_per_winter_misses': {r['id']: [r['pub'], site_class(r['cp'], 10, 25)] for r in rows
                                        if site_class(r['cp'], 10, 25) != TARGET[r['pub']]}}
    for key in ('ch', 'cp'):
        n, low, high = fit(rows, key, grids[key])
        out[f'best_fit_on_all_sites_{key}'] = {'exact': n, 'cutoffs': [low, high]}
        for label, field in (('leave_one_region_out', 'group'), ('leave_one_country_out', 'country')):
            total = 0
            for fold in sorted({r[field] for r in rows}):
                train = [r for r in rows if r[field] != fold]
                _, low, high = fit(train, key, grids[key])
                total += exact([r for r in rows if r[field] == fold], key, low, high)
            out[f'{label}_{key}'] = total
    return out


# ---------- 2. Insured freeze losses against the model, the grid and stations ----------
def auroc(score, label):
    pos, neg = score[label], score[~label]
    return float(np.mean([(p > n) + 0.5 * (p == n) for p in pos for n in neg])) if len(pos) and len(neg) else None


def skill(frame, column, colder_is_riskier=False):
    """AUROC of the within-site rank of one predictor for loss years, with a 90% bootstrap interval."""
    rank = frame.groupby('pin')[column].rank(pct=True)
    rank = (1 - rank if colder_is_riskier else rank).values
    label = frame.loss.values
    rng, draws = np.random.default_rng(1), []
    for _ in range(600):
        i = rng.integers(0, len(frame), len(frame))
        a = auroc(rank[i], label[i])
        if a is not None:
            draws.append(a)
    return {'auroc': round(auroc(rank, label), 3), 'p05': round(float(np.percentile(draws, 5)), 2),
            'p95': round(float(np.percentile(draws, 95)), 2)}


def spring_window(site, month_before=False):
    """Published bloom months plus the following month (open flowers and green fruit)."""
    bloom = sorted(site.get('bloom_months') or [])
    months = set(bloom) | {m % 12 + 1 for m in bloom}
    if month_before:
        months.add((min(bloom) - 2) % 12 + 1)
    return sorted(months)


def freeze_loss():
    col = pd.read_parquet(ROOT / 'data/evidence/derived/rma-col/rma_col_blueberry.parquet')
    sob = pd.read_parquet(ROOT / 'data/evidence/derived/rma-sobtpu/rma_sobtpu_blueberry.parquet')
    grid = xr.open_zarr(str(ROOT / 'data/normalized/global/met_daily'), consolidated=False).tmin_c
    pairs = pd.read_parquet(ROOT / 'data/evidence/derived/station-truth/daily_pairs.parquet')
    pairs = pairs[(pairs.grid_at == 'pin') & (pairs.basis == 'local_night') & pairs.pin_id.isin(list(COUNTY))].copy()
    nights = len(pairs)
    pairs = pairs[pairs.bias_c.abs() <= 10]   # station readings such as -38 C in August pass the source QC flags
    model_rows, station_rows = [], {False: [], True: []}
    for pin, fips in COUNTY.items():
        site = REG[pin]
        liability = sob[sob.fips == fips].groupby('commodity_year').liability.sum()
        paid = col[(col.fips == fips) & (col.cause_family == 'freeze')].groupby('commodity_year').indemnity.sum()
        tmin = grid.sel(lat=site['lat'], lon=site['lon'], method='nearest').load().to_series()
        tmin.index = pd.to_datetime(tmin.index)
        months = spring_window(site)
        for w in SNAP[pin]['production']['seasons']:
            year, m = w['winter_year'], w.get('metrics') or {}
            if year not in liability.index or liability[year] <= 0 or m.get('flower_freeze_days') is None:
                continue
            cold = tmin[(tmin.index.year == year) & (tmin.index.month.isin(months))]
            model_rows.append({'pin': pin, 'year': year, 'share': float(paid.get(year, 0.0)) / liability[year],
                               'model_bloom_freeze_days': m['flower_freeze_days'],
                               'model_any_stage_freeze_days': sum(m.get(k) or 0 for k in ('bud_freeze_days', 'flower_freeze_days', 'fruit_frost_days')),
                               'grid_nights': int((cold <= FREEZE_C).sum()), 'grid_lowest': float(cold.min()),
                               'model_flowering_start': (w.get('flowering') or [None])[0]})
        near = pairs[pairs.pin_id == pin]
        if near.empty:
            continue
        near = near[near.station_id == near.groupby('station_id').size().idxmax()]
        for wider in (False, True):
            months = spring_window(site, wider)
            for year in range(2011, 2026):
                if year not in liability.index or liability[year] <= 0:
                    continue
                part = near[(near.date.dt.year == year) & (near.date.dt.month.isin(months))]
                if len(part) < 0.8 * sum(calendar.monthrange(year, m)[1] for m in months):
                    continue
                station_rows[wider].append({'pin': pin, 'year': year, 'share': float(paid.get(year, 0.0)) / liability[year],
                                            'station_lowest': float(part.station_tmin_c.min()), 'grid_lowest': float(part.grid_tmin_c.min()),
                                            'station_nights': int((part.station_tmin_c <= FREEZE_C).sum()),
                                            'grid_nights': int((part.grid_tmin_c <= FREEZE_C).sum())})
    model = pd.DataFrame(model_rows)
    model['loss'] = model.share >= LOSS_SHARE
    worst, quiet = model[model.share >= 0.10].sort_values('share', ascending=False), model[model.share < 0.01]
    out = {'definition': 'loss year = freeze and frost indemnity of at least 5% of county liability; skill = AUROC of the within-site rank',
           'county_years': len(model), 'loss_years': int(model.loss.sum()), 'sites': int(model.pin.nunique()),
           'model_bloom_freeze_days': skill(model, 'model_bloom_freeze_days'),
           'model_any_stage_freeze_days': skill(model, 'model_any_stage_freeze_days'),
           'grid_nights_in_published_spring_window': skill(model, 'grid_nights'),
           'grid_lowest_in_published_spring_window': skill(model, 'grid_lowest', True),
           'worst_years_10pct': {'n': len(worst), 'model_flagged_bloom_freeze': int((worst.model_bloom_freeze_days > 0).sum()),
                                 'grid_night_in_window': int((worst.grid_nights > 0).sum()),
                                 'rows': [[r.pin, int(r.year), round(r.share, 2), int(r.model_bloom_freeze_days), round(r.grid_lowest, 1), r.model_flowering_start]
                                          for r in worst.itertuples()]},
           'no_loss_years_under_1pct': {'n': len(quiet), 'model_flagged_bloom_freeze': int((quiet.model_bloom_freeze_days > 0).sum()),
                                        'grid_night_in_window': int((quiet.grid_nights > 0).sum())},
           'night_pairs': nights, 'night_pairs_dropped_over_10C_apart': nights - len(pairs)}
    for wider, name in ((False, 'station_check'), (True, 'station_check_one_month_earlier')):
        frame = pd.DataFrame(station_rows[wider])
        frame['loss'] = frame.share >= LOSS_SHARE
        out[name] = {'county_years': len(frame), 'loss_years': int(frame.loss.sum()),
                     'station_lowest': skill(frame, 'station_lowest', True), 'grid_lowest': skill(frame, 'grid_lowest', True),
                     'station_nights': skill(frame, 'station_nights'), 'grid_nights': skill(frame, 'grid_nights'),
                     'grid_minus_station_lowest_mean_c': round(float((frame.grid_lowest - frame.station_lowest).mean()), 2)}
    return out


# ---------- 3. Observed bloom and ripening dates at Poplarville, and the chill requirement ----------
def read_xlsx(path):
    """First sheet of an .xlsx as rows of strings; standard library only."""
    z = zipfile.ZipFile(path)
    shared = [html.unescape(''.join(re.findall(r'<t[^>]*>(.*?)</t>', si, flags=re.S)))
              for si in re.findall(r'<si>(.*?)</si>', z.read('xl/sharedStrings.xml').decode('utf-8'), flags=re.S)]
    rows = []
    for row in re.findall(r'<row [^>]*>(.*?)</row>', z.read('xl/worksheets/sheet1.xml').decode('utf-8'), flags=re.S):
        cells = {}
        for attrs, inner in re.findall(r'<c ([^>]*?)(?:/>|>(.*?)</c>)', row, flags=re.S):
            value = re.search(r'<v>(.*?)</v>', inner or '', flags=re.S)
            if value is None:
                continue
            column = 0
            for ch in re.match(r'r="([A-Z]+)', re.search(r'r="[A-Z]+\d+"', attrs).group(0)).group(1):
                column = column * 26 + ord(ch) - 64
            cells[column - 1] = shared[int(value.group(1))] if 't="s"' in attrs else value.group(1)
        rows.append(cells)
    width = max(max(r) for r in rows if r) + 1
    return [[r.get(i) for i in range(width)] for r in rows]


def day_of_year(text, year):
    return (dt.date.fromisoformat(text) - dt.date(year, 1, 1)).days + 1


def season_median(rows, pick):
    """Median date over winters, measured from 1 November so that December and January sort correctly."""
    offsets = [(dt.date.fromisoformat(pick(r)) - dt.date(r['winter_year'] - 1, 11, 1)).days for r in rows]
    return (dt.date(2001, 11, 1) + dt.timedelta(days=int(statistics.median(offsets)))).strftime('%d %b') if offsets else None


def poplarville(xlsx):
    table = read_xlsx(xlsx)
    sheet = pd.DataFrame(table[1:], columns=table[0])
    number = lambda name: pd.to_numeric(sheet[name], errors='coerce').dropna().values
    seen = {2021: (number('BLOOM21'), number('RIP21'), number('FDP21')), 2022: (number('BLOOM22'), number('RIP22'), number('FDP22'))}
    column = lambda frame, name: pd.to_numeric(frame[name], errors='coerce')
    florida = sheet[sheet['Name'].str.lower().isin({n.lower() for n in FLORIDA})]
    florida_median = {2021: (float(column(florida, 'BLOOM21').median()), float(column(florida, 'RIP21').median())),
                      2022: (float(column(florida, 'BLOOM22').median()), float(column(florida, 'RIP22').median()))}
    moved = {'bloom': (column(sheet, 'BLOOM22') - column(sheet, 'BLOOM21')).dropna(),
             'ripening': (column(sheet, 'RIP22') - column(sheet, 'RIP21')).dropna()}
    out = {'observed': {y: {'genotypes_bloom': len(b), 'genotypes_ripening': len(r),
                            'bloom_day_p05_p50_p95': [round(float(np.percentile(b, p)), 1) for p in (5, 50, 95)],
                            'ripening_day_p05_p50_p95': [round(float(np.percentile(r, p)), 1) for p in (5, 50, 95)],
                            'fruit_development_days_p05_p50_p95': [round(float(np.percentile(f, p)), 1) for p in (5, 50, 95)]}
                        for y, (b, r, f) in seen.items()},
           'florida_cultivars': {'names': sorted(florida['Name']), 'median_bloom_day': {y: round(v[0], 1) for y, v in florida_median.items()},
                                 'median_ripening_day': {y: round(v[1], 1) for y, v in florida_median.items()}},
           'observed_2022_minus_2021_days': {k: {'genotypes': len(v), 'median': round(float(v.median()), 1), 'p10': round(float(v.quantile(.1)), 1),
                                                 'p90': round(float(v.quantile(.9)), 1)} for k, v in moved.items()},
           'poplarville': {}, 'other_sites': {}}
    land = LandMask(ROOT)
    for pin in ('us-ms-poplarville', 'us-fl-waldo', 'us-fl-citra', 'us-ga-alma', 'us-nc-burgaw', 'us-fl-plant-city'):
        site = REG[pin]
        hourly, _ = L.hourly_for(site['lat'], site['lon'])
        daily = extract(ROOT, site['lat'], site['lon'], land, padding=True)[0].set_index('time')
        published = set(site.get('bloom_months') or [])
        out['other_sites'][pin] = {'published_bloom_months': sorted(published), 'by_requirement': {}}
        for hours in (50, 100, 150, 200, 300, 400):
            PROFILES['check'] = {**PROFILES['stage_thermal_v3'], 'chill_requirement_hours': hours, 'managed_cycle_scan': False}
            result = analyse(hourly.tmean_c, daily, site['lat'], 'check', dewpoint=hourly.dewpoint_mean_c, lon=site['lon'])
            done = [s for s in result['seasons'] if s['status'] == 'complete' and s.get('flowering')]
            mid_month = lambda s: (dt.date.fromisoformat(s['flowering'][0])
                                   + (dt.date.fromisoformat(s['flowering'][1]) - dt.date.fromisoformat(s['flowering'][0])) / 2).month
            out['other_sites'][pin]['by_requirement'][hours] = {
                'winters_with_calendar': len(done),
                'median_flowering': [season_median(done, lambda s: s['flowering'][0]), season_median(done, lambda s: s['flowering'][1])],
                'winters_bloom_midpoint_in_published_months': sum(mid_month(s) in published for s in done),
                'winters_with_bloom_freeze': sum((s['metrics'].get('flower_freeze_days') or 0) > 0 for s in done)}
            if pin != 'us-ms-poplarville':
                continue
            years = {}
            for s in done:
                year = s['winter_year']
                if year not in seen:
                    continue
                bloom, ripe, _ = seen[year]
                f0, f1 = (day_of_year(x, year) for x in s['flowering'])
                h0, h1 = (day_of_year(x, year) for x in s['harvest'])
                years[year] = {'flowering': s['flowering'], 'harvest': s['harvest'],
                               'bloom_midpoint_minus_observed_median_days': round((f0 + f1) / 2 - float(np.median(bloom)), 1),
                               'harvest_midpoint_minus_observed_median_days': round((h0 + h1) / 2 - float(np.median(ripe)), 1),
                               'bloom_dates_inside_window': [int(((bloom >= f0) & (bloom <= f1)).sum()), len(bloom)],
                               'ripening_dates_inside_window': [int(((ripe >= h0) & (ripe <= h1)).sum()), len(ripe)],
                               'bloom_midpoint_to_harvest_midpoint_days': round((h0 + h1) / 2 - (f0 + f1) / 2, 1),
                               'flowering_start_minus_florida_median_days': round(f0 - florida_median[year][0], 1),
                               'flowering_midpoint_minus_florida_median_days': round((f0 + f1) / 2 - florida_median[year][0], 1),
                               'harvest_start_minus_florida_ripening_median_days': round(h0 - florida_median[year][1], 1),
                               'flowering_midpoint_day': (f0 + f1) / 2}
            out['poplarville'][hours] = {'years': years, 'model_flowering_midpoint_2022_minus_2021_days': (
                years[2022]['flowering_midpoint_day'] - years[2021]['flowering_midpoint_day'] if len(years) == 2 else None)}
    return out


if __name__ == '__main__':
    print(json.dumps({'made_from': 'reports/ui_snapshots.json (stage_thermal_v3, 50 h), benchmark_sites.json, rma-col, rma-sobtpu, '
                                   'station-truth daily_pairs, met_daily, the hourly archive and the ARS Poplarville table',
                      'production_system_rules': class_rules(), 'insured_freeze_losses': freeze_loss(),
                      'poplarville_dates': poplarville(sys.argv[1])}, indent=1))
