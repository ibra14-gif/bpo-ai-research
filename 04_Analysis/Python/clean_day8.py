"""Build Day 8 CSV tables. Python 3.10+, no external dependencies."""
import csv
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory, NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / '03_Data'
OUT = DATA / 'Clean'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(file, key, raw=False):
    path = DATA / ('Raw' if raw else 'Processed') / (file + '.csv')
    result = {}
    with path.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            clean = {k: v.strip() for k, v in row.items()}
            ident = clean[key] if key else clean['company_id'] + '-' + clean['fiscal_year']
            require(ident and ident not in result, (file, ident))
            result[ident] = clean
    return result


def years(period):
    if not period:
        return '', ''
    match = re.fullmatch(r'(\d{4})(?:/(\d{2}))?', period)
    require(match, period)
    start, end = match.groups()
    last = int(start) + int(end is not None)
    require(not end or last % 100 == int(end), period)
    return start, str(last)


def build():
    finance = read('company_financial_performance', None)
    panel = read('ai_financial_panel', None)
    events = read('ai_adoption_implementation', 'event_id')
    outcomes = read('ai_outcomes', 'metric_id')
    clients = read('client_satisfaction', 'research_id')
    cases = read('ai_replacement_cases', 'case_id')
    workforce = read('workforce_outcomes', 'id')
    sources = read('ai_source_register', 'source_id', True)
    for sid, r in read('day6_sources', 'source_id', True).items():
        if sid in sources:
            require(sources[sid]['source_url'] == r['source_url'], sid)
        else:
            sources[sid] = dict(r, publication_year='', limitations='')
        sources[sid]['day6_title'] = r['title']
    for r in sources.values():
        r.setdefault('day6_title', '')

    for group in (events, outcomes, clients, cases, workforce):
        for key, r in group.items():
            require(sources[r['source_id']]['source_url'] == r['source_url'], key)

    # Flags follow Day 4 notes. Blank means no flag in this review.
    acquisitions = {'TP-2023': 'Majorel', 'TP-2025': 'ZP Better Together',
                    'CNXC-2023': 'Webhelp', 'CNXC-2024': 'Webhelp_first_full_year'}
    for key, r in finance.items():
        p = panel[key]
        impairment = ''
        if 'penurunan nilai' in r['notes']:
            match = re.search(r'USD ([\d.,]+) juta', r['notes'])
            require(match and r['currency'] == 'USD', key)
            millions = Decimal(match[1].replace('.', '').replace(',', '.'))
            impairment = str(int(millions * 1_000_000))
        require(date.fromisoformat(r['fiscal_end']).year == int(r['fiscal_year']), key)
        basis = {'=': 'reported', '~': 'approximate', '>': 'lower_bound'}[r['employee_basis']]
        require(bool(r['revenue_per_employee']) == (basis != 'lower_bound'), key)
        require(bool(r['revenue_growth']) == (r['fiscal_year'] != '2020'), key)
        require(bool(p['ai_revenue_usd']) == bool(p['ai_revenue_source']), key)
        r.update(financial_key=key, headcount_basis=basis,
                 growth_status='available' if r['revenue_growth'] else 'no_prior_year',
                 rpe_status=basis if r['employee_count'] else 'excluded_lower_bound',
                 acquisition_note=acquisitions.get(key, ''),
                 impairment_usd=impairment,
                 ai_records=p['ai_records'],
                 ai_coverage='recorded' if int(p['ai_records']) else 'no_record',
                 ai_services_revenue_usd=p['ai_revenue_usd'],
                 ai_services_source=p['ai_revenue_source'],
                 ai_services_status='available' if p['ai_revenue_usd'] else 'not_in_dataset')

    companies = {r['company_id'] for r in finance.values()}
    for eid, r in events.items():
        status = 'linked' if r['financial_key'] else (
            'outside_period' if r['company_id'] in companies else 'outside_group_sample')
        r.update(link_status=status, implementation_status=(
            'year_known' if r['implementation_year'] else 'year_unknown'))
        if status == 'linked':
            require(r['financial_key'] in finance, eid)

    for mid, r in outcomes.items():
        require(r['event_id'] in events, mid)
        if r['upper_value']:
            require(float(r['upper_value']) >= float(r['value']), mid)
        r.update(value_unit='fraction' if r['unit'] == 'Persen' else r['unit'],
                 year_status='year_known' if r['measurement_year'] else 'year_unknown')

    for rid, r in clients.items():
        r['start_year'], r['end_year'] = years(r['survey_year'])
        r['value_status'] = 'available' if r['value'] else 'not_disclosed'
        r['shared_metric_id'] = {'R13': 'M008', 'R14': 'M009'}.get(rid, '')
        r['value_unit'] = {'Poin': 'points', 'Tidak dirinci': 'unknown',
                           'Proporsi': 'fraction', 'CSAT': 'fraction',
                           'Skor %': 'fraction', 'Diagnostik': 'fraction'}[r['unit']]
        if r['shared_metric_id']:
            require(outcomes[r['shared_metric_id']]['source_id'] == r['source_id'], rid)
    for group in (clients, workforce):
        for r in group.values():
            r['sample_status'] = 'available' if r['sample_size'] else 'not_in_dataset'
    for r in workforce.values():
        r['value_unit'] = 'fraction'
    for cid, r in cases.items():
        require(not r['event_id'] or r['event_id'] in events, cid)
        r['confirmation_status'] = {'false': 'unconfirmed', 'true': 'confirmed'}[
            r['full_vendor_replacement_confirmed'].lower()]

    return {'financial_panel': finance, 'ai_events': events, 'ai_outcomes': outcomes,
            'client_satisfaction': clients, 'replacement_cases': cases,
            'workforce_outcomes': workforce, 'sources': sources}


def main():
    subprocess.run([sys.executable, '-X', 'utf8', str(Path(__file__).with_name('audit_day7.py'))],
                   check=True, stdout=sys.stderr)
    tables = build()
    expected = dict(financial_panel=30, ai_events=18, ai_outcomes=25,
                    client_satisfaction=16, replacement_cases=9, workforce_outcomes=7, sources=40)
    require({k: len(v) for k, v in tables.items()} == expected, 'Review new coverage')
    counts = Counter(r['financial_key'] for r in tables['ai_events'].values())
    for key, row in tables['financial_panel'].items():
        require(int(row['ai_records']) == counts[key], key)
    OUT.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=OUT) as tmp:
        for name, table in tables.items():
            path = Path(tmp) / (name + '.csv')
            rows = list(table.values())
            with path.open('w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
                writer.writeheader()
                writer.writerows(rows)
            with path.open(encoding='utf-8', newline='') as f:
                require(list(csv.DictReader(f)) == rows, name)
        for path in Path(tmp).glob('*.csv'):
            # Inherit the output folder's Windows permissions, not the private staging directory's.
            with NamedTemporaryFile(dir=OUT, delete=False) as copy:
                copy.write(path.read_bytes())
            Path(copy.name).replace(OUT / path.name)
    print(json.dumps(expected))


if __name__ == '__main__':
    main()

